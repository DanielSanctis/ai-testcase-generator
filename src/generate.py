import os, sys, pathlib, argparse
from rich import print
from pydantic import ValidationError
from src.core.schema import TestCaseBatch
from src.core.filters import filter_batch
from src.core.exporters import export_csv, export_excel
from src.clients.openai_client import generate_with_openai
from src.clients.mock_client import generate_with_mock

def read_file(path: str) -> str:
    return pathlib.Path(path).read_text(encoding="utf-8")

def main():
    parser = argparse.ArgumentParser(description="AI-Assisted Test Case Generator")
    parser.add_argument("--feature", required=True, help="Feature name (e.g., Login)")
    parser.add_argument("--stories", required=True, help="Path to user stories/requirements (txt/md)")
    parser.add_argument("--mode", choices=["openai", "mock"], default="mock", help="LLM mode")
    parser.add_argument("--model", default="gpt-4o-mini", help="OpenAI model (if mode=openai)")
    parser.add_argument("--types", nargs="*", choices=["positive", "negative", "boundary"], help="Filter by case types")
    parser.add_argument("--priorities", nargs="*", choices=["P0", "P1", "P2"], help="Filter by priority")
    parser.add_argument("--outdir", default="outputs", help="Output directory")
    parser.add_argument("--excel", action="store_true", help="Also export an Excel workbook")
    args = parser.parse_args()

    stories_text = read_file(args.stories)
    instructions = pathlib.Path("src/prompts/generation_instructions.txt").read_text(encoding="utf-8")

    if args.mode == "openai":
        if not os.environ.get("OPENAI_API_KEY"):
            print("[red]ERROR:[/red] OPENAI_API_KEY not set.")
            sys.exit(1)
        batch = generate_with_openai(args.feature, stories_text, instructions, model=args.model)
    else:
        batch = generate_with_mock(args.feature, stories_text, instructions)

    # Validate against Pydantic model (defense in depth)
    try:
        TestCaseBatch.model_validate(batch)
    except ValidationError as e:
        print("[red]Schema validation failed[/red]")
        print(e)
        sys.exit(1)

    # Optional filtering
    batch = filter_batch(batch, args.types, args.priorities)

    # Ensure outdir exists
    os.makedirs(args.outdir, exist_ok=True)

    # Export CSVs
    cases_csv, steps_csv = export_csv(batch, args.outdir)
    print(f"[green]CSV written:[/green] {cases_csv}, {steps_csv}")

    if args.excel:
        xlsx = os.path.join(args.outdir, "test_cases.xlsx")
        export_excel(batch, xlsx)
        print(f"[green]Excel written:[/green] {xlsx}")

if __name__ == "__main__":
    main()
