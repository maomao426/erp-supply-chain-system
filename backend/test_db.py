from app.database.session import get_session
from app.modules.auth.service import create_user

db = next(get_session())

try:
    user = create_user(db,"test001","123456","test@xxx.com")
    print("创建成功：",user.username)
except Exception as e:
    import traceback
    traceback.print_exc()