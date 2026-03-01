import os
from jinja2 import Environment, FileSystemLoader


class HTMLGenerator:
    def __init__(self, template_dir='templates'):
        self.template_dir = template_dir
        self.env = Environment(loader=FileSystemLoader(template_dir))
    
    def generate(self, ticket_info, output_path='output/ticket_order.html'):
        template = self.env.get_template('ticket_template.html')
        
        status_color = '#4caf50'
        status_icon = '✅'
        if ticket_info['order_status'] == '改签票':
            status_color = '#ff9800'
            status_icon = '🔄'
        elif ticket_info['order_status'] == '待支付':
            status_color = '#f44336'
            status_icon = '⏳'
        
        html_content = template.render(
            order_number=ticket_info['order_number'],
            order_date=ticket_info['order_date'],
            train_number=ticket_info['train_number'],
            departure_station=ticket_info['departure_station'],
            arrival_station=ticket_info['arrival_station'],
            departure_time=ticket_info['departure_time'],
            arrival_time=ticket_info['arrival_time'],
            departure_date=ticket_info['departure_date'],
            arrival_date=ticket_info['arrival_date'],
            passenger_name=ticket_info['passenger_name'],
            seat_info=ticket_info['seat_info'],
            ticket_type=ticket_info['ticket_type'],
            price=ticket_info['price'],
            order_status=ticket_info['order_status'],
            duration=ticket_info['duration'],
            status_color=status_color,
            status_icon=status_icon
        )
        
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        return output_path


if __name__ == '__main__':
    from info_parser import InfoParser
    from ocr_recognizer import OCRRecognizer
    
    recognizer = OCRRecognizer()
    results = recognizer.get_text_with_positions('../photo/a1.jpg')
    
    parser = InfoParser(results)
    info = parser.parse()
    
    generator = HTMLGenerator('../templates')
    output_path = generator.generate(info)
    
    print(f"HTML文件已生成: {output_path}")
