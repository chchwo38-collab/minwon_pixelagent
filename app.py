#############################################################
from flask import Flask, render_template
from flask_socketio import SocketIO
from openai import OpenAI
import pandas as pd
import threading
import time

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

# API 설정
client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key="00000000000000000000)
MODEL = "openai/gpt-4o-mini"

# 에이전트들의 위치 및 상태
agent_map = {
    "분류": {"x": 100, "y": 200, "color": "#3498db"},
    "검색": {"x": 300, "y": 200, "color": "#2ecc71"},
    "작성": {"x": 500, "y": 200, "color": "#e67e22"},
    "검수": {"x": 700, "y": 200, "color": "#9b59b6"}
}

def emit_status(agent_name, status, target_x=None, target_y=None):
    socketio.emit('agent_update', {
        'agent': agent_name,
        'status': status,
        'x': target_x if target_x else agent_map[agent_name]['x'],
        'y': target_y if target_y else agent_map[agent_name]['y'],
        'color': agent_map[agent_name]['color']
    })

def process_single_row(row):
    """각 민원 데이터를 AI 에이전트가 처리"""
    # 1. 분류 에이전트
    emit_status("분류", "분류 중", 100, 200)
    time.sleep(1.5) # 실제 AI 작업 흉내
    
    # 2. 검색 에이전트
    emit_status("검색", "지식 검색", 300, 200)
    time.sleep(1.5)
    
    # 3. 작성 에이전트
    emit_status("작성", "답변 작성", 500, 200)
    time.sleep(1.5)
    
    # 4. 검수 에이전트
    emit_status("검수", "최종 검수", 700, 200)
    time.sleep(1.5)

@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('start')
def start_processing():
    def run_all():
        file_path = "C:/nia/1782341096215_file.xlsx" # 본인의 파일명 확인
        df = pd.read_excel(file_path)
        
        for _, row in df.iterrows():
            process_single_row(row)
        
        socketio.emit('agent_update', {'agent': '시스템', 'status': '완료', 'color': 'red'})

    threading.Thread(target=run_all).start()

if __name__ == '__main__':
  socketio.run(app, debug=False, use_reloader=False)

