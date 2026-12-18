from rules import DuplicateRowsRule,RequiredColumnsRule
import pytest
@pytest.mark.parametrize(
    "rows,columns,expected",
    [
        ([{"id":"1","name":"Asha","email":"Asha@gmail.com"},{"id":"2","name":"Bob","email":"Bob@gmail.com"}],
         ["id","name"],
         []),
        ([{"id":"1","name":"Asha","email":"Asha@gmail.com"},{"id":"1","name":"Asha","email":"Asha@gmail.com"}],
        ["id","name"],
         ["row 3: duplicate of row 2"]),
        ([{"id":"1","name":"Asha","email":"Asha@gmail.com"},
          {"id":"2","name":"Bob","email":"Bob@gmail.com"},{"id":"1","name":"Asha","email":"Asha@gmail.com"}],
        ["id","name"],
         ["row 4: duplicate of row 2"]),
        ([{"id":"1","name":"Asha","email":"Asha@gmail.com"},
          {"id":"2","name":"Bob","email":"Bob@gmail.com"},{"id":"1","name":"Asha","email":"Asha@gmail.com"},
         {"id":"2","name":"Bob","email":"Bob@gmail.com"}],
        ["id","name"],
         ["row 4: duplicate of row 2","row 5: duplicate of row 3"]),
    ],
)
def test_duplicate_row_rule(rows,columns,expected):
  rule=DuplicateRowsRule()
  problems=rule.check(rows,columns)
  assert problems==expected
@pytest.mark.parametrize(
  "rows,columns,expected",
  [
    ([{"id":"1","name":"Asha","email":"Asha@gmail.com"},{"id":"2","name":"Bob","email":"Bob@gmail.com"}],
    ["id","name"],[]),
    (
      [{"id":"1","name":"Asha","email":"Asha@gmail.com"},{"id":"2","name":"","email":"Bob@gmail.com"}],
    ["id","name"],["row 3: blank column name"]
    ),
    (
      [{"id":"1","name":" ","email":"Asha@gmail.com"},{"id":"2","name":"Bob","email":"Bob@gmail.com"}],
    ["id","name"],["row 2: blank column name"]
    ),
    (
      [{"id":"1","name":"","email":""}],
    ["id","name","email"],["row 2: blank column name","row 2: blank column email"]
    )
  ]
)
def test_blank_column_rule(rows,columns,expected):
  rule=RequiredColumnsRule(columns)
  problems=rule.check(rows,columns)
  assert problems==expected