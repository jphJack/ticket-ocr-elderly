import os
import sys
import argparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ocr_recognizer import OCRRecognizer
from info_parser import InfoParser
from html_generator import HTMLGenerator


def main():
    parser = argparse.ArgumentParser(description='火车票OCR识别与HTML生成工具')
    parser.add_argument('image_path', help='火车票图片路径')
    parser.add_argument('-o', '--output', default='output/ticket_order.html', help='输出HTML文件路径')
    parser.add_argument('--no-gpu', action='store_true', help='不使用GPU加速')
    
    args = parser.parse_args()
    
    if not os.path.exists(args.image_path):
        print(f"错误: 图片文件不存在 - {args.image_path}")
        return 1
    
    print("=" * 50)
    print("火车票OCR识别与HTML生成工具")
    print("=" * 50)
    
    print("\n[1/3] 正在进行OCR识别...")
    recognizer = OCRRecognizer(use_gpu=not args.no_gpu)
    ocr_results = recognizer.get_text_with_positions(args.image_path)
    print(f"    识别到 {len(ocr_results)} 个文字区域")
    
    print("\n[2/3] 正在解析信息...")
    info_parser = InfoParser(ocr_results)
    ticket_info = info_parser.parse()
    
    print("    解析结果:")
    print(f"    - 订单号: {ticket_info['order_number']}")
    print(f"    - 车次: {ticket_info['train_number']}")
    print(f"    - 出发站: {ticket_info['departure_station']}")
    print(f"    - 到达站: {ticket_info['arrival_station']}")
    print(f"    - 发车时间: {ticket_info['departure_date']['full']} {ticket_info['departure_time']}")
    print(f"    - 到达时间: {ticket_info['arrival_date']['full']} {ticket_info['arrival_time']}")
    print(f"    - 乘客: {ticket_info['passenger_name']}")
    print(f"    - 座位: {ticket_info['seat_info']['full']}")
    print(f"    - 票类型: {ticket_info['ticket_type']}")
    print(f"    - 票价: ¥{ticket_info['price']}")
    print(f"    - 状态: {ticket_info['order_status']}")
    
    print("\n[3/3] 正在生成HTML...")
    template_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'templates')
    html_generator = HTMLGenerator(template_dir)
    output_path = html_generator.generate(ticket_info, args.output)
    
    print(f"\n{'=' * 50}")
    print(f"✅ 完成! HTML文件已生成: {output_path}")
    print(f"{'=' * 50}")
    
    return 0


if __name__ == '__main__':
    sys.exit(main())
