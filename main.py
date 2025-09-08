from services.utils import (
    normalize_row,
    print_summary,
    read_csv,
    write_header,
    write_row_csv,
)

import click


@click.command()
@click.option("--file-name", "-f", default="sample.csv", help="Input CSV file name")
@click.option("--output-file", "-o", default="output.csv", help="Output CSV file name")
@click.option("--summary/--no-summary", default=True, help="Show processing summary")
def cli(file_name, output_file, summary):
    main(
        file_name=file_name,
        output_file=output_file,
        summary=summary,
    )


def main(
    file_name: str = "sample.csv",
    output_file: str = "output.csv",
    summary: bool = True,
):
    rows = read_csv(file_name)
    skipped_phone = 0
    skipped_date = 0
    valid = 0
    proceeded = 0

    for index, row in enumerate(rows):
        proceeded += 1
        if index == 0:
            write_header(output_file, row)
        phone, date = normalize_row(row)

        if not phone:
            skipped_phone += 1
        if not date:
            skipped_date += 1
        if not all([phone, date]):
            continue

        row.update({"phone": phone, "dob": date})
        write_row_csv(output_file, row)
        valid += 1

    if summary:
        print_summary(proceeded, skipped_phone, skipped_date, valid)


if __name__ == "__main__":
    cli()
