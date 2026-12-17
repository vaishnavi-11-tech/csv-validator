"""Validation rules for CSV files."""
class Rule:
    """Base class for CSV validation rules.

    Contract:
        Subclasses must implement `check(self, rows, header)` to inspect parsed
        CSV data and report validation errors.

        Args:
            rows: A list of row dictionaries mapping column names to cell values.
            header: A list of column names in header order.

        Returns:
            A list of human-readable problem strings (e.g.,
            'row 2: blank column email'). Returns an empty list if valid.
    """
    def check(self, rows: list[dict[str, str]], header: list[str]) -> list[str]:
        """Validate CSV rows against the rule."""
        raise NotImplementedError("Subclasses must implement check(rows, header)")
class RequiredColumnsRule(Rule):
    """Checks that specified columns are non-blank in every row."""
    def __init__(self, columns: list[str]) -> None:
        self.columns = columns

    def check(self, rows: list[dict[str, str]], header: list[str]) -> list[str]:
        problems: list[str] = []
        for row_number, row in enumerate(rows, start=2):
            for name in self.columns:
                value = row.get(name) or ""
                if value.strip() == "":
                    problems.append(f"row {row_number}: blank column {name}")
        return problems

class DuplicateRowsRule(Rule):
    """Checks for exact duplicate rows across all header columns."""
    def check(self,rows,header):
        seen={}
        problems=[]
        for row_number,row in enumerate(rows,start=2):
            key=tuple(row.get(name,"") for name in header)
            earlier=seen.get(key)
            if earlier is not None:
                problems.append(f'row {row_number}: duplicate of row {earlier}')
            else:
                seen[key]=row_number
        return problems