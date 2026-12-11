"""Recalculate numeric answer keys using Python arithmetic, independent of JS scoring.
This checks authored numeric formulas, not full curriculum or pedagogy validation.
"""
import ast,json,math,operator
from pathlib import Path
root=Path(__file__).resolve().parents[1]
ops={ast.Add:operator.add,ast.Sub:operator.sub,ast.Mult:operator.mul,ast.Div:operator.truediv,ast.Pow:operator.pow}
def calc(n):
 if isinstance(n,ast.Expression):return calc(n.body)
 if isinstance(n,ast.Constant) and type(n.value) in (int,float):return n.value
 if isinstance(n,ast.UnaryOp) and isinstance(n.op,(ast.USub,ast.UAdd)):return (-1 if isinstance(n.op,ast.USub) else 1)*calc(n.operand)
 if isinstance(n,ast.BinOp) and type(n.op) in ops:return ops[type(n.op)](calc(n.left),calc(n.right))
 raise ValueError('Unsupported arithmetic')
questions=json.loads((root/'data/questions.json').read_text())
count=0
for q in questions:
 if q['type']!='number':continue
 actual=calc(ast.parse(q['calc'],mode='eval'))
 assert math.isclose(actual,q['answer'],rel_tol=1e-9,abs_tol=1e-9),(q['id'],actual,q['answer'])
 count+=1
print(f'PASS: {count} numeric answer formulas independently recalculated in Python.')
