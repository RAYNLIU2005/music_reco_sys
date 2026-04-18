# 从mysql 读取数据写入文件# 导入pymysql
import pymysql
import json
import random
import time

# ---------------------------------------去除多余的字-----------------------------------------------------------------------------
# # 定义一个函数
# # 这个函数用来创建连接(连接数据库用）
# def mysql_db():
#     # 连接数据库肯定需要一些参数
#     conn = pymysql.connect(
#         host="192.168.248.147",
#         port=3306,
#         database="library",
#         charset="utf8",
#         user="root",
#         passwd="wzy562400."
#     )
#     # 打开数据库可能会有风险，所以添加异常捕捉
#     try:
#         with conn.cursor() as cursor:
#             # 准备SQL语句
#             sql = "select id, m_author from book"
           
#             # 执行SQL语句
#             cursor.execute(sql)
            
#             # 执行完SQL语句后的返回结果都是保存在cursor中
#             # 所以要从cursor中获取全部数据
#             datas = cursor.fetchall()
            
#             # print(datas)
#             print("开始写入数据")
#             index = 0
#             for data in datas:
#                 id = data[0]
#                 m_author = data[1]
#                 if m_author != None:
#                     if m_author.endswith('编'):
#                         author = m_author[:-1]
#                         print(m_author)
#                         print(author)
#                         print('-----------------------------')

#                         with conn.cursor() as cursor1:
#                             sql1 = "update book set m_author = '%s' where id = %d" % (author, id)
#                             print(sql1)
#                             cursor1.execute(sql1)
#                             conn.commit()
#                             index += 1

       
#             print("结束写入数据:"+str(index))
#     except Exception as e:
#         print("数据库操作异常：\n", e)
#     finally:
#         # 不管成功还是失败，都要关闭数据库连接
#         conn.close()


# if __name__ == '__main__':
#     mysql_db()



# ---------------------------------------行为表赋值图书id-----------------------------------------------------------------------------

# # 定义一个函数
# # 这个函数用来创建连接(连接数据库用）
# def mysql_db():
#     # 连接数据库肯定需要一些参数
#     conn = pymysql.connect(
#         host="192.168.248.147",
#         port=3306,
#         database="library",
#         charset="utf8",
#         user="root",
#         passwd="wzy562400."
#     )
#     # 打开数据库可能会有风险，所以添加异常捕捉
#     try:
#         with conn.cursor() as cursor:
#             # 准备SQL语句
#             sql = "select id, m_title from reader_action"
           
#             # 执行SQL语句
#             cursor.execute(sql)
            
#             # 执行完SQL语句后的返回结果都是保存在cursor中
#             # 所以要从cursor中获取全部数据
#             datas = cursor.fetchall()
            
#             # print(datas)
#             print("开始写入数据")
#             index = 0
#             for data in datas:
#                 id = data[0]
#                 m_title = data[1]
#                 if m_title != None:
#                     title = m_title.replace('"' , ' ')
#                     sql1 = 'select id from book where m_title = \"%s\"' % (title)
#                     print(sql1)
#                     cursor.execute(sql1)
#                     datas1 = cursor.fetchall()
   
#                     for data1 in datas1:
#                         book_id = data1[0]
#                         sql2 = 'update reader_action set book_id = \"%s\" where id = %d' % (book_id, id)
#                         cursor.execute(sql2)
#                         conn.commit()
#                         index += 1

       
#             print("结束写入数据:"+str(index))
#     except Exception as e:
#         print("数据库操作异常：\n", e)
#     finally:
#         # 不管成功还是失败，都要关闭数据库连接
#         conn.close()


# if __name__ == '__main__':
#     mysql_db()


# ---------------------------------------行为表赋值读者id-----------------------------------------------------------------------------

# # 定义一个函数
# # 这个函数用来创建连接(连接数据库用）
# def mysql_db():
#     # 连接数据库肯定需要一些参数
#     conn = pymysql.connect(
#         host="192.168.248.147",
#         port=3306,
#         database="library",
#         charset="utf8",
#         user="root",
#         passwd="wzy562400."
#     )
#     # 打开数据库可能会有风险，所以添加异常捕捉
#     try:
#         with conn.cursor() as cursor:
#             # 准备SQL语句
#             sql = "select id from reader_action where reader_id is null"
           
#             # 执行SQL语句
#             cursor.execute(sql)
            
#             # 执行完SQL语句后的返回结果都是保存在cursor中
#             # 所以要从cursor中获取全部数据
#             datas = cursor.fetchall()
            
#             # print(datas)
#             print("开始写入数据")
#             index = 0
#             for data in datas:
#                 id = data[0]
#                 randm = random.randint(0,5001)
#                 sql1 = 'select id, reader_no from reader where id = %d' % (randm)
#                 print(sql1)
#                 cursor.execute(sql1)
#                 datas1 = cursor.fetchall()

#                 for data1 in datas1:
#                     reader_id = data1[0]
#                     reader_no = data1[1]
#                     print(reader_id)
#                     print(reader_no)
#                     sql2 = 'update reader_action set reader_no = \"%s\",reader_id=%d where id = %d' % (reader_no,reader_id, id)
#                     print(sql2)
#                     cursor.execute(sql2)
#                     conn.commit()
#                     index += 1
#                 # if reader_no != None:
#                 #     reeader = reader_no
#                 #     sql1 = 'select id from reader where reader_no = \"%s\"' % (reeader)
#                 #     print(sql1)
#                 #     cursor.execute(sql1)
#                 #     datas1 = cursor.fetchall()
   
#                 #     for data1 in datas1:
#                 #         reader_id = data1[0]
#                 #         sql2 = 'update reader_action set reader_id = \"%s\" where id = %d' % (reader_id, id)
#                 #         cursor.execute(sql2)
#                 #         conn.commit()
#                 #         index += 1

       
#             print("结束写入数据:"+str(index))
#     except Exception as e:
#         print("数据库操作异常：\n", e)
#     finally:
#         # 不管成功还是失败，都要关闭数据库连接
#         conn.close()


# if __name__ == '__main__':
#     mysql_db()


# ---------------------------------------处理时间-----------------------------------------------------------------------------

# 定义一个函数
# 这个函数用来创建连接(连接数据库用）
# def mysql_db():
#     # 连接数据库肯定需要一些参数
#     conn = pymysql.connect(
#         host="192.168.248.147",
#         port=3306,
#         database="library",
#         charset="utf8",
#         user="root",
#         passwd="wzy562400."
#     )
#     # 打开数据库可能会有风险，所以添加异常捕捉
#     try:
#         with conn.cursor() as cursor:
#             # 准备SQL语句
#             sql = "select id, lend_date, ret_date from reader_action"
           
#             # 执行SQL语句
#             cursor.execute(sql)
            
#             # 执行完SQL语句后的返回结果都是保存在cursor中
#             # 所以要从cursor中获取全部数据
#             datas = cursor.fetchall()
            
#             # print(datas)
#             print("开始写入数据")
#             index = 0
#             for data in datas:
#                 id = data[0]
#                 startDate = data[1]
#                 endDate = data[2]

#                 start1 = startDate[:10]
#                 start2 = startDate[10:]
#                 end1 = endDate[:10]
#                 end2 = endDate[10:]

#                 start = start1 + ' '+start2
#                 end = end1 + ' '+end2

#                 sql1 = 'update reader_action set lend_date = \"%s\",ret_date=\"%s\" where id = %d' % (start,end, id)
#                 print(sql1)
#                 cursor.execute(sql1)
#                 conn.commit()
#                 index += 1
 

       
#             print("结束写入数据:"+str(index))
#     except Exception as e:
#         print("数据库操作异常：\n", e)
#     finally:
#         # 不管成功还是失败，都要关闭数据库连接
#         conn.close()


# if __name__ == '__main__':
#     mysql_db()


# ---------------------------------------行为表赋值图书id-----------------------------------------------------------------------------

# 定义一个函数
# 这个函数用来创建连接(连接数据库用）
def mysql_db():
    # 连接数据库肯定需要一些参数
    conn = pymysql.connect(
        host="192.168.248.147",
        port=3306,
        database="library",
        charset="utf8",
        user="root",
        passwd="wzy562400."
    )
    # 打开数据库可能会有风险，所以添加异常捕捉
    try:
        with conn.cursor() as cursor:
            # 准备SQL语句
            sql = "select id, book_id from reader_action"
           
            # 执行SQL语句
            cursor.execute(sql)
            
            # 执行完SQL语句后的返回结果都是保存在cursor中
            # 所以要从cursor中获取全部数据
            datas = cursor.fetchall()
            
            # print(datas)
            print("开始写入数据")
            index = 0
            for data in datas:
                id = data[0]
                book_id = data[1]
                if book_id != None:
                    sql1 = 'select call_no from book where id = %d' % (book_id)
                    print(sql1)
                    cursor.execute(sql1)
                    datas1 = cursor.fetchall()
   
                    for data1 in datas1:
                        call_no = data1[0]
                        sql2 = 'update reader_action set call_no = \"%s\" where id = %d' % (call_no, id)
                        cursor.execute(sql2)
                        conn.commit()
                        index += 1

       
            print("结束写入数据:"+str(index))
    except Exception as e:
        print("数据库操作异常：\n", e)
    finally:
        # 不管成功还是失败，都要关闭数据库连接
        conn.close()


if __name__ == '__main__':
    mysql_db()