from datetime import datetime, timedelta, timezone
from passlib.context import CryptContext
from jose import JWTError, jwt
from pydantic import BaseModel

#---配置
#哈希算法用bcrypt
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

#JWT配置
SECRET_KEY = "a_key"
ALGORITHM = "HS256"  #使用的签名算法
ACCESS_TOKEN_EXPIRE_MINUTES = 30  # Token有效期（分钟）

#---Pydantic 模型
class TokenData(BaseModel):
    """
    解码JWT Token后存储其中包含的用户信息。
    """
    username: str | None = None

#---辅助函数
def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    验证密码是否匹配
    参数:
        plain_password: 用户输入的密码。
        hashed_password: 数据库中的哈希密码。
    
    返回:
        bool: 密码匹配则返回 True，否则返回 False。
    """
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    """
    将密码哈希化。
    """
    return pwd_context.hash(password)
def create_access_token(data: dict) -> str:
    """
    根据给定的数据创建一个新的JWT Access Token。
    """
    to_encode = data.copy()
    
    # 设置 Token 的过期时间
    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    
    #使用密钥和算法对 payload 进行编码签名
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    
    return encoded_jwt

def decode_access_token(token: str) -> TokenData | None:
    """
    解码、验证 JWT Token。
    
    参数:
        token: 从客户端 Authorization 头部获取的 JWT 字符串。
        
    返回:
        TokenData: 如果 Token 有效，则返回包含用户名的 Pydantic 模型。
        None: 如果 Token 无效。
    """
    try:
        #解码token
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        #从payload中获取用户名
        username: str = payload.get("sub")
        if username is None:
            # 如果 "sub" 声明不存在，则 Token 无效
            return None
        # 返回包含用户名的TokenData对象
        return TokenData(username=username)
    except JWTError:
        # 如果解码过程中发生任何错误，Token 无效。
        return None