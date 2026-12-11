from pathlib import Path
import json,math
from fractions import Fraction
from docx import Document
from docx.shared import Inches,Pt,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
ROOT=Path(__file__).resolve().parents[1]
lessons=json.loads((ROOT/'data/lessons.json').read_text());questions=json.loads((ROOT/'data/questions.json').read_text())
def answer(q,lang):
 if q['type']=='choice':return 'ABCD'[q['answer']]+'. '+q['options'][q['answer']][lang]
 if q['type']=='expression':return q['answerText']
 if q['type']=='matching':return ', '.join(q['answer'])
 v=q['answer'];f=Fraction(v).limit_denominator(1000)
 return str(f) if f.denominator not in [1,2,4,5,10,20,25,50,100] else format(v,'.6g')
def make(l,lang,kind):
 T=lambda vi,en:en if lang=='en' else vi;L=lambda o:o[lang]
 doc=Document();sec=doc.sections[0];sec.page_width=Inches(8.5);sec.page_height=Inches(11);sec.top_margin=sec.bottom_margin=sec.left_margin=sec.right_margin=Inches(.8)
 for name in ['Normal','Title','Heading 1','Heading 2']:
  style=doc.styles[name];style.font.name='Times New Roman';style.font.size=Pt(12 if name=='Normal' else 17 if name=='Title' else 14);style.font.color.rgb=RGBColor(0,0,0)
  rf=style.element.get_or_add_rPr().get_or_add_rFonts()
  for a in ['asciiTheme','hAnsiTheme','eastAsiaTheme','cstheme']:rf.attrib.pop(qn('w:'+a),None)
  style.paragraph_format.space_after=Pt(5);style.paragraph_format.line_spacing=1.05
 for border in doc.styles['Title'].element.xpath('./w:pPr/w:pBdr/w:bottom'):border.set(qn('w:val'),'nil')
 names={'plan':T('Kế hoạch bài dạy','Lesson plan'),'worksheet':T('Phiếu bài tập','Worksheet'),'answers':T('Đáp án và hướng dẫn','Answers and guidance')}
 doc.add_paragraph('MathBridge AI 2.0',style='Title');doc.add_paragraph(names[kind]+': '+L(l['title']),style='Heading 1')
 doc.add_paragraph(f"{l['topic']} — "+T('Lớp ','Grade ')+str(l['grade'])+' — 40 '+T('phút','minutes'))
 p=doc.add_paragraph(T('Bản chờ giáo viên duyệt. Ngày cập nhật: 11/12/2026.','Pending teacher review. Updated: 11 December 2026.'));p.runs[0].italic=True
 if kind=='plan':
  doc.add_paragraph(T('Mục tiêu','Learning goals'),style='Heading 2')
  for x in l['objectives']:doc.add_paragraph(L(x),style='List Bullet')
  doc.add_paragraph(T('Thiết bị và chuẩn bị','Equipment and preparation'),style='Heading 2');doc.add_paragraph(T('Máy tính hoặc điện thoại; máy chiếu nếu có. Mở mô hình trước khi dạy, tải học liệu khi có mạng.','Computer or phone; projector if available. Open the model beforehand and download resources while online.'))
  doc.add_paragraph(T('Tiến trình 40 phút','40-minute lesson sequence'),style='Heading 2')
  steps=[('5′',T('Khởi động: ','Warm-up: ')+L(l['warmup'])),('10′',T('Khám phá: ','Explore: ')+L(l['discovery'])),('8′',T('Kiến thức: ','Knowledge: ')+L(l['theory'][0])),('7′',T('Ví dụ: ','Examples: ')+ '; '.join(L(e['title']) for e in l['examples'])),('7′',T('Luyện 5 câu, đọc phản hồi; hỗ trợ học sinh bằng câu hỏi gợi ý.','Complete 5 questions, review feedback and support learners with prompts.')),('3′',T('3 câu kiểm tra nhanh; giao bài vận dụng làm tiếp ở nhà.','Use 3 quick-check questions and assign application as follow-up.'))]
  for dur,txt in steps:doc.add_paragraph(dur+' — '+txt)
  doc.add_paragraph(T('Đánh giá và phân hóa','Assessment and differentiation'),style='Heading 2');doc.add_paragraph(T('Đánh giá cách giải thích, điều kiện và phép tính. Nền tảng: mở gợi ý; vận dụng: yêu cầu đơn vị; phát triển tư duy: thay đổi giả thiết. Không coi một đáp án sai là chẩn đoán năng lực.','Assess explanation, conditions and calculation. Foundation: offer hints; application: require units; reasoning: vary assumptions. One wrong answer is not a diagnosis.'))
 else:
  if kind=='worksheet':doc.add_paragraph(T('Mã học sinh: __________________  Ngày: __________','Student code: __________________  Date: __________'))
  for i,id in enumerate(l['quiz']):
   q=next(q for q in questions if q['id']==id);p=doc.add_paragraph();p.paragraph_format.keep_with_next=True;p.add_run(f'{i+1}. '+L(q['prompt'])).bold=True
   if kind=='answers':doc.add_paragraph(T('Đáp án: ','Answer: ')+answer(q,lang));doc.add_paragraph(L(q['explanation']))
   else:
    if q['type']=='choice':doc.add_paragraph('   '.join('ABCD'[j]+'. '+L(o) for j,o in enumerate(q['options'])))
    if q['type']=='matching':doc.add_paragraph(' / '.join(L(x) for x in q['items'])+' → '+', '.join(q['choices']))
    doc.add_paragraph(T('Trả lời và giải thích: __________________________________','Answer and explanation: _______________________________'))
  doc.add_paragraph(T('Vận dụng tự luận','Open application'),style='Heading 2');doc.add_paragraph(L(l['application']))
  if kind=='answers':doc.add_paragraph(T('Chấm tự luận theo tiêu chí: giả thiết, công thức/phương pháp, phép tính, đơn vị và kiểm tra kết quả. Không tự động chấm lời giải tự do.','Review the application for assumptions, method, calculation, units and checks. Free responses are not automatically graded.'))
 footer=sec.footer.paragraphs[0];footer.text=T('MathBridge AI. Học liệu tự biên soạn có AI hỗ trợ. CC BY 4.0.','MathBridge AI. Original AI-assisted draft. CC BY 4.0.');footer.runs[0].font.size=Pt(9)
 path=ROOT/'resources'/f'grade-{l["grade"]}'/lang;path.mkdir(parents=True,exist_ok=True);doc.save(path/f'{l["id"]}-{kind}.docx')
for l in lessons:
 for lang in ['vi','en']:
  for kind in ['plan','worksheet','answers']:make(l,lang,kind)
print('Generated 96 editable DOCX resources')
