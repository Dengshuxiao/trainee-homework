# 待办清单服务
Flask + SQLite 待办接口服务，数据持久化，重启服务后数据保留。

## 环境安装
```bash
pip install flask

## 启动服务
python week04/app.py

## 接口
- `GET /todos`：获取全部待办
- `GET /todos?q=关键词`：按内容模糊筛选待办
- `POST /todos`：新增待办，请求体 JSON `{"content":"xxx"}`
- `PUT /todos/<id>`：修改指定 id 的待办
- `DELETE /todos/<id>`：删除指定 id 的待办

## 状态码说明
- 200：查询 / 修改 / 删除成功
- 201：新增成功
- 400：请求格式错误、参数非法
- 404：没有匹配数据

## curl测试案例
# 新增待办
curl -X POST -H "Content-Type:application/json" -d '{"content":"完成flask作业"}' http://127.0.0.1:5000/todos

# 查询全部待办
curl http://127.0.0.1:5000/todos

# 关键词过滤
curl http://127.0.0.1:5000/todos?q=flask

# 修改待办（替换 id）
curl -X PUT -H "Content-Type:application/json" -d '{"content":"修改后的内容"}' http://127.0.0.1:5000/todos/1

# 删除待办（替换 id）
curl -X DELETE http://127.0.0.1:5000/todos/1

# 新增待办，POST 请求，发送 JSON 数据 400
curl -i -X POST -H "Content-Type:application/json" -d '{}' http://127.0.0.1:5000/todos

# 带查询参数 GET 请求，展示完整响应 404
curl -i http://127.0.0.1:5000/todos?q=aaaaabbbbb

# 持久化测试
curl -X POST -H "Content-Type:application/json" -d '{"content":"持久化测试"}' http://127.0.0.1:5000/todos
curl http://127.0.0.1:5000/todos
