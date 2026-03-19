"""
.env 파일을 자동으로 로드하는 실행 래퍼.
python run.py 로 실행하세요.
"""
from dotenv import load_dotenv
load_dotenv()
from x_content_bot import main
main()
