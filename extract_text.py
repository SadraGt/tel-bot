from paddleocr import PaddleOCR
ocr = PaddleOCR(use_angle_cls=True, lang='fa')
import os
def file_finder():
    for filename in os.listdir(os.getcwd()):
            if filename.lower().endswith('.jpeg'):
                path=os.path.join(os.getcwd(), filename)
    return path
result = ocr.predict(file_finder())
text=''
for blk in result:
        texts = blk.get("rec_texts", [])
        if isinstance(texts, list):
            joined = " ".join(texts)
            
            text += joined + " "

print(text)