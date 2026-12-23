# 待办清单服务
## 运行方式
1. 安装依赖：`pip install flask`
2. 进入 week04 目录
3. 启动服务：`python app.py`
4. 访问地址：http://127.0.0.1:5000

## 接口说明
- GET /todos：获取全部待办
- GET /todos?q=关键词：按标题模糊搜索
- POST /todos：新增待办，请求体传 json `{"title":"xxx"}`

## curl 示例
```bash
# 获取全部待办
curl http://127.0.0.1:5000/todos

# 新增一条待办
curl -X POST -H "Content-Type:application/json" -d '{"title":"写作业"}' http://127.0.0.1:5000/todos

# 关键词搜索，q 后面换成你要搜索的内容
curl http://127.0.0.1:5000/todos?q=作业

## 测试错误 POST（应该返回 400）
curl -X POST -H "Content-Type: application/json" -d '{}' "http://127.0.0.1:5000/todos"

