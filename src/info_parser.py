import re
from datetime import datetime, timedelta


class InfoParser:
    def __init__(self, ocr_results):
        self.ocr_results = ocr_results
        self.all_text_list = [item['text'] for item in ocr_results]
        self.all_text = ' '.join(self.all_text_list)
        
        self.first_ticket_end = 0
        for i, text in enumerate(self.all_text_list):
            if '已改签' in text or '退款详情' in text:
                self.first_ticket_end = i
                break
        
        if self.first_ticket_end == 0:
            self.first_ticket_end = len(self.all_text_list)
        
        self.first_ticket_texts = self.all_text_list[:self.first_ticket_end]
        
        self.city_list = [
            '北京', '上海', '广州', '深圳', '天津', '重庆', '成都', '杭州', '武汉', '西安',
            '南京', '苏州', '郑州', '长沙', '济南', '青岛', '大连', '沈阳', '哈尔滨', '长春',
            '石家庄', '太原', '呼和浩特', '兰州', '银川', '西宁', '乌鲁木齐', '拉萨', '昆明',
            '贵阳', '南宁', '海口', '三亚', '福州', '厦门', '南昌', '合肥', '衡水', '徐州',
            '唐山', '秦皇岛', '包头', '大庆', '齐齐哈尔', '无锡', '宁波', '温州', '金华',
            '烟台', '潍坊', '临沂', '淄博', '常州', '镇江', '扬州', '淮安', '连云港', '盐城',
            '泰州', '宿迁', '嘉兴', '湖州', '绍兴', '台州', '丽水', '安庆', '蚌埠', '阜阳',
            '芜湖', '淮南', '马鞍山', '铜陵', '黄山', '滁州', '宿州', '六安', '亳州', '池州',
            '宣城', '莆田', '三明', '泉州', '漳州', '南平', '龙岩', '宁德', '景德镇', '萍乡',
            '九江', '新余', '鹰潭', '赣州', '吉安', '宜春', '抚州', '上饶', '洛阳', '开封',
            '平顶山', '安阳', '鹤壁', '新乡', '焦作', '濮阳', '许昌', '漯河', '三门峡', '南阳',
            '商丘', '信阳', '周口', '驻马店', '济源', '黄石', '十堰', '宜昌', '襄阳', '鄂州',
            '荆门', '孝感', '荆州', '黄冈', '咸宁', '随州', '恩施', '仙桃', '潜江', '天门',
            '神农架', '株洲', '湘潭', '衡阳', '邵阳', '岳阳', '常德', '张家界', '益阳', '郴州',
            '永州', '怀化', '娄底', '湘西', '东莞', '中山', '珠海', '汕头', '佛山', '韶关',
            '湛江', '肇庆', '江门', '茂名', '惠州', '梅州', '汕尾', '河源', '阳江', '清远',
            '潮州', '揭阳', '云浮'
        ]
    
    def parse(self):
        return {
            'order_number': self._extract_order_number(),
            'train_number': self._extract_train_number(),
            'departure_station': self._extract_departure_station(),
            'arrival_station': self._extract_arrival_station(),
            'departure_time': self._extract_departure_time(),
            'arrival_time': self._calculate_arrival_time(),
            'departure_date': self._extract_departure_date(),
            'arrival_date': self._calculate_arrival_date(),
            'passenger_name': self._extract_passenger_name(),
            'seat_info': self._extract_seat_info(),
            'ticket_type': self._extract_ticket_type(),
            'price': self._extract_price(),
            'order_status': self._extract_order_status(),
            'order_date': self._extract_order_date(),
            'duration': self._extract_duration()
        }
    
    def _extract_order_number(self):
        for text in self.first_ticket_texts:
            if '订单号' in text:
                pattern = r'[A-Z]{2}\d{8}'
                match = re.search(pattern, text)
                if match:
                    return match.group()
        return ''
    
    def _extract_train_number(self):
        for text in self.first_ticket_texts:
            if '>' in text:
                pattern = r'[GDKTCZL]\d{1,4}'
                match = re.search(pattern, text)
                if match:
                    return match.group() + '次列车'
        return ''
    
    def _extract_departure_station(self):
        found_stations = []
        for text in self.first_ticket_texts:
            for city in self.city_list:
                if city in text and city not in found_stations:
                    found_stations.append(city)
        
        if found_stations:
            return found_stations[0]
        return ''
    
    def _extract_arrival_station(self):
        found_stations = []
        for text in self.first_ticket_texts:
            for city in self.city_list:
                if city in text and city not in found_stations:
                    found_stations.append(city)
        
        if len(found_stations) >= 2:
            return found_stations[1]
        elif len(found_stations) == 1:
            return found_stations[0]
        return ''
    
    def _extract_duration(self):
        for text in self.first_ticket_texts:
            if '历时' in text:
                pattern = r'(\d+)小时(\d+)分'
                match = re.search(pattern, text)
                if match:
                    hours, minutes = match.groups()
                    return f"{hours}小时{minutes}分钟"
        return ''
    
    def _extract_departure_time(self):
        for text in self.first_ticket_texts:
            if re.match(r'^\d{2}:\d{2}$', text):
                return text
        return ''
    
    def _calculate_arrival_time(self):
        dep_time = self._extract_departure_time()
        duration = self._extract_duration()
        
        if dep_time and duration:
            try:
                dep_h, dep_m = map(int, dep_time.split(':'))
                
                dur_h = 0
                dur_m = 0
                h_match = re.search(r'(\d+)小时', duration)
                m_match = re.search(r'(\d+)分钟', duration)
                if h_match:
                    dur_h = int(h_match.group(1))
                if m_match:
                    dur_m = int(m_match.group(1))
                
                total_minutes = dep_h * 60 + dep_m + dur_h * 60 + dur_m
                arr_h = (total_minutes // 60) % 24
                arr_m = total_minutes % 60
                
                return f"{arr_h:02d}:{arr_m:02d}"
            except:
                pass
        
        return ''
    
    def _extract_departure_date(self):
        for text in self.first_ticket_texts:
            if '发车时间' in text:
                pattern = r'(\d{4})\.(\d{2})\.(\d{2})'
                match = re.search(pattern, text)
                if match:
                    year, month, day = match.groups()
                    date = datetime(int(year), int(month), int(day))
                    weekdays = ['星期一', '星期二', '星期三', '星期四', '星期五', '星期六', '星期日']
                    weekday = weekdays[date.weekday()]
                    return {
                        'year': year,
                        'month': month,
                        'day': day,
                        'weekday': weekday,
                        'full': f"{int(month)}月{int(day)}日"
                    }
        return {'year': '', 'month': '', 'day': '', 'weekday': '', 'full': ''}
    
    def _calculate_arrival_date(self):
        dep_date = self._extract_departure_date()
        dep_time = self._extract_departure_time()
        arr_time = self._calculate_arrival_time()
        
        if dep_date['year'] and dep_time and arr_time:
            try:
                dep_hour = int(dep_time.split(':')[0])
                arr_hour = int(arr_time.split(':')[0])
                
                if arr_hour < dep_hour:
                    date = datetime(int(dep_date['year']), int(dep_date['month']), int(dep_date['day']))
                    date = date + timedelta(days=1)
                    weekdays = ['星期一', '星期二', '星期三', '星期四', '星期五', '星期六', '星期日']
                    return {
                        'year': str(date.year),
                        'month': str(date.month).zfill(2),
                        'day': str(date.day).zfill(2),
                        'weekday': weekdays[date.weekday()],
                        'full': f"{date.month}月{date.day}日"
                    }
            except:
                pass
        
        return dep_date
    
    def _extract_passenger_name(self):
        for text in self.first_ticket_texts:
            if re.match(r'^[\u4e00-\u9fa5]{2,4}$', text):
                if text not in ['学生票', '成人票', '改签票', '已支付', '硬卧', '软卧', '硬座', '软座', '改签', '退票', '订单详情', '经停站', '变更到站', '退款详情', '已改签']:
                    return text
        return ''
    
    def _extract_seat_info(self):
        for text in self.first_ticket_texts:
            if '硬卧' in text and '车' in text:
                pattern = r'硬卧(\d+)车(\d+)号([上下中]铺)'
                match = re.search(pattern, text)
                if match:
                    car, seat, seat_type = match.groups()
                    return {
                        'car': car,
                        'seat': seat,
                        'type': seat_type,
                        'full': f"硬卧 · {car}车厢 · {seat}号{seat_type}"
                    }
            elif '软卧' in text and '车' in text:
                pattern = r'软卧(\d+)车(\d+)号([上下中]铺)'
                match = re.search(pattern, text)
                if match:
                    car, seat, seat_type = match.groups()
                    return {
                        'car': car,
                        'seat': seat,
                        'type': seat_type,
                        'full': f"软卧 · {car}车厢 · {seat}号{seat_type}"
                    }
            elif '硬座' in text:
                return {
                    'car': '',
                    'seat': '',
                    'type': '硬座',
                    'full': '硬座'
                }
            elif '软座' in text:
                return {
                    'car': '',
                    'seat': '',
                    'type': '软座',
                    'full': '软座'
                }
            elif '二等座' in text:
                return {
                    'car': '',
                    'seat': '',
                    'type': '二等座',
                    'full': '二等座'
                }
            elif '一等座' in text:
                return {
                    'car': '',
                    'seat': '',
                    'type': '一等座',
                    'full': '一等座'
                }
            elif '商务座' in text:
                return {
                    'car': '',
                    'seat': '',
                    'type': '商务座',
                    'full': '商务座'
                }
        return {'car': '', 'seat': '', 'type': '', 'full': ''}
    
    def _extract_ticket_type(self):
        for text in self.first_ticket_texts:
            if '学生票' in text:
                return '学生票'
        return '成人票'
    
    def _extract_price(self):
        for text in self.first_ticket_texts:
            if '￥' in text:
                pattern = r'￥(\d+\.?\d*)'
                match = re.search(pattern, text)
                if match:
                    price_str = match.group(1)
                    try:
                        price = float(price_str)
                        return f"{price:.1f}"
                    except:
                        pass
        return ''
    
    def _extract_order_status(self):
        for text in self.first_ticket_texts:
            if text == '改签票':
                return '改签票'
        return '已支付'
    
    def _extract_order_date(self):
        for text in self.first_ticket_texts:
            if '下单时间' in text:
                pattern = r'(\d{4})\.(\d{2})\.(\d{2})'
                match = re.search(pattern, text)
                if match:
                    year, month, day = match.groups()
                    return f"{year}.{month}.{day}"
        return ''
