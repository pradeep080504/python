from flask import Flask, request
import pymysql
server_connect=pymysql.connect(host="localhost",port=3308,user="root",password="",database="institute",cursorclass=pymysql.cursors.DictCursor)
query_ecxcutor=server_connect.cursor()
app=Flask(__name__)
@app.route("/student")
def student():
    try:
        query="select * from student"
        query_ecxcutor.execute(query)
        data=query_ecxcutor.fetchall()
        return {"massage":"student data retrived successfully","data":data}
    except:
        return ("error:",student)
    
@app.route("/student",methods=["post"])
def insert_data():
    try:
        data=request.json
        values=tuple(data.values())
        query="insert into student value('',%s,%s,%s)"
        query_ecxcutor.execute(query,values)
        server_connect.commit()
        return {"massage":"insert data successfully"}
    except Exception as e:
        return {"error:",str(e)}
# @app.route("/student",methods=["post"])
# def insert_student():
#     try:
#         data=request.json
#         values=tuple(data.values())
#         query="insert into student values ('',%s,%s,%s)"
#         query_ecxcutor.execute(query,values)
#         server_connect.commit()
#         return {"massage:","student added sucessfully"}
#     except Exception as e:
#         return {"error:",str(e)}
    
# @app.route("/student/<id>",methods=["delete"])
# def delete_student(id):
#     try:
#         query=f"delete from student wher id={id}"
#         query_ecxcutor.execute(query)
#         server_connect.commit()
#         return {"message","delete sucessfully"}
#     except Exception as e:
#         return {"error:",str(e)}
# from flask import Flask
# import pymysql
# server_connect=pymysql.connect(host="localhost",port=3308,user="root",password="",database="institute",cursorclass=pymysql.cursors.DictCursor)
# query_executor=server_connect.cursor()
# app= Flask(__name__)
# @app.route("/student")
# def all():
#     query="select * from student"
#     query_executor.execute(query)
#     data=query_executor.fetchall()
#     return "data select successfuly",data
# @app.route("/check/port",methods=["post"])
# def test_post():
#     query_execution.ex


# {
#     "name":"pradeep",
#     "age":21,
#     "address":"bangalure"
# }