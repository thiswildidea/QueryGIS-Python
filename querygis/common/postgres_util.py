import datetime
import json
import logging
import os

import psycopg2
from psycopg2 import extras

logger = logging.getLogger(__name__)


class PostgresUtil:
    """
    PostgreSQL工具类
    """

    def _get_connect(self):
        """
        获取PostgreSQL链接
        :return:
        """
        host = os.getenv("PG_HOST", os.getenv("DBHOST", "postgres"))
        port = int(os.getenv("PG_PORT", "5432"))
        user = os.getenv("PG_USER", os.getenv("DBUSER", "postgres"))
        password = os.getenv("PG_PASSWORD", os.getenv("DBPASSWORD", "123qweasdzxc"))
        database = os.getenv("PG_DATABASE", os.getenv("DBDATABASE", "shdata"))

        conn = psycopg2.connect(
            host=host,
            port=port,
            user=user,
            password=password,
            database=database,
        )
        return conn

    def query_postgres(self, sql_query):
        """
        @param: sql_query 查询的sql语句
        @return 查询结果
        """
        conn = self._get_connect()
        cursor = conn.cursor()
        cursor.execute(sql_query)
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return result

    def insert(self, sql: str, params: tuple):
        """

        :param sql:
        :param params:
        :return:
        """
        conn = self._get_connect()
        try:
            with conn.cursor() as cursor:
                cursor.execute(sql, params)
                inserted_id = cursor.lastrowid  # 获取插入记录的 ID
            conn.commit()
        finally:
            conn.close()
        return inserted_id

    def update_params(self, sql: str, params: []):
        """

        :param sql:
        :param params:
        :return:
        """
        conn = self._get_connect()
        cursor = conn.cursor()
        cursor.execute(sql, params)
        result = cursor.fetchall()
        conn.commit()
        cursor.close()
        conn.close()
        return result

    def update(self, sql: str):
        """

        :param sql:
        :return:
        """
        conn = self._get_connect()
        cursor = conn.cursor()
        cursor.execute(sql)
        result = cursor.fetchall()
        conn.commit()
        cursor.close()
        conn.close()
        return result

    def query_postgres_dict(self, sql_query):
        """
        @param: sql_query 查询的sql语句
        @return 查询结果
        """
        conn = self._get_connect()
        cursor = conn.cursor()
        cursor.execute(sql_query)
        rows = cursor.fetchall()
        index = cursor.description
        result = []
        for res in rows:
            row = {}
            for i in range(len(index)):
                if isinstance(res[i], datetime.datetime):
                    value = res[i].strftime("%Y-%m-%d %H:%M:%S")
                    row[index[i][0]] = value
                else:
                    row[index[i][0]] = res[i]

            result.append(row)

        cursor.close()
        conn.close()
        return result

    def query_postgres_dict_params(self, sql_query, params=None):
        """
        执行带参数的SQL查询并返回结果字典列表。

        :param sql_query: 查询的SQL语句，可以包含占位符（%s）
        :param params: SQL语句中的参数列表或元组，默认为None
        :return: 查询结果的字典列表
        """
        conn = None
        cursor = None
        try:
            conn = self._get_connect()
            cursor = conn.cursor()
            cursor.execute(sql_query, params or ())
            rows = cursor.fetchall()
            index = cursor.description

            result = []
            for res in rows:
                row = {}
                for i in range(len(index)):
                    if isinstance(res[i], datetime.datetime):
                        value = res[i].strftime("%Y-%m-%d %H:%M:%S")
                        row[index[i][0]] = value
                    else:
                        row[index[i][0]] = res[i]

                result.append(row)

            return result
        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()

    def execute_postgres(self, sql):
        """
        @param: sql_query 查询的sql语句
        @return 查询结果
        """
        conn = self._get_connect()
        cursor = conn.cursor()
        cursor.execute(sql)
        result = cursor.fetchall()
        conn.commit()
        cursor.close()
        conn.close()
        return result

    def get_multiple_tables_column_comments(self, tables, dbname="shdata"):
        """
        获取PostgreSQL表schema信息

        Args:
            tables 表名称
            dbname 数据库名称

        Return:
            {
              "schema": [
                {
                  "tableName": "table_1",
                  "schema": [
                    {
                      "column": "name",
                      "comment": "姓名"
                    }
                  ]
                }
              ]
            }
        """
        connection = None
        try:
            connection = self._get_connect()
            result_data = {"schema": []}
            with connection.cursor() as cursor:
                for table in tables:
                    # 查询每个表的列信息及注释
                    sql = f"""
                            SELECT a.attname AS "column", 
                                   col_description(c.oid, a.attnum) AS "comment"
                            FROM pg_class c
                            JOIN pg_attribute a ON a.attrelid = c.oid
                            JOIN pg_namespace n ON n.oid = c.relnamespace
                            WHERE n.nspname = '{dbname}' 
                              AND c.relname = '{table}'
                              AND a.attnum > 0
                              AND NOT a.attisdropped;
                            """
                    cursor.execute(sql)

                    # 获取查询结果并构造字典
                    columns_info = [{"column": col, "comment": comment} for col, comment in cursor.fetchall()]

                    # 将当前表的列信息添加到结果数据中
                    result_data["schema"].append({"tableName": table, "schemaData": columns_info})

            return result_data
        except psycopg2.Error as e:
            logger.error(f"get_multiple_tables_column_comments error {e}")
        finally:
            if connection:
                connection.close()

    def query_ex(self, query: str):
        """
        Execute SQL and return column desc and result

        Args:
            query SQL query to run

        Returns:
            Json: {"column":[],result:[]}
        """
        logger.info(f"query_sql: {query}")
        if not query:
            return json.dumps({"column": [], "result": []})

        connection = None
        try:
            connection = self._get_connect()
            with connection.cursor() as cursor:
                cursor.execute(query)
                column_names = [desc[0] for desc in cursor.description]
                rows = cursor.fetchall()

                result = []
                index = cursor.description
                for res in rows:
                    row = {}
                    for i in range(len(index)):
                        if isinstance(res[i], datetime.datetime):
                            value = res[i].strftime("%Y-%m-%d %H:%M:%S")
                            row[index[i][0]] = value
                        else:
                            row[index[i][0]] = res[i]
                    result.append(row)

                return {"column": column_names, "result": result}
        except psycopg2.Error as e:
            logger.error(f"query_ex error query_sql: {query},{e}")
            return None
        finally:
            if connection:
                connection.close()

    def batch_insert(self, sql: str, data_list: list):
        """
        执行批量插入操作。

        :param sql: 插入语句模板，其中应包含占位符(%s)，用于后续的数据填充。
        :param data_list: 包含要插入数据的列表，每个元素都是一个元组或列表，
                          对应于单次插入操作中的所有字段值。
        :return: 成功时返回True，失败时抛出异常。
        """
        conn = None
        try:
            conn = self._get_connect()
            with conn.cursor() as cursor:
                extras.execute_batch(cursor, sql, data_list)
            conn.commit()
            return True
        except psycopg2.Error as e:
            logger.error(f"batch_insert error {e}")
            if conn:
                conn.rollback()
            raise
        finally:
            if conn:
                conn.close()
