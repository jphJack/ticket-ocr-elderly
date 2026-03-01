import os
from rapidocr_onnxruntime import RapidOCR


class OCRRecognizer:
    def __init__(self, use_gpu=False):
        self.ocr = RapidOCR()
    
    def load_image(self, image_path):
        if not os.path.exists(image_path):
            raise FileNotFoundError(f"图片文件不存在: {image_path}")
        return image_path
    
    def recognize(self, image_path):
        image_path = self.load_image(image_path)
        result, elapse = self.ocr(image_path)
        
        text_list = []
        if result:
            for item in result:
                position = item[0]
                text = item[1]
                confidence = item[2]
                text_list.append({
                    'text': text,
                    'confidence': confidence,
                    'position': position
                })
        
        return text_list
    
    def get_all_text(self, image_path):
        results = self.recognize(image_path)
        return [item['text'] for item in results]
    
    def get_text_with_positions(self, image_path):
        results = self.recognize(image_path)
        return results


if __name__ == '__main__':
    recognizer = OCRRecognizer()
    image_path = '../photo/a1.jpg'
    texts = recognizer.get_all_text(image_path)
    
    print("识别到的文字:")
    for i, text in enumerate(texts, 1):
        print(f"{i}. {text}")
