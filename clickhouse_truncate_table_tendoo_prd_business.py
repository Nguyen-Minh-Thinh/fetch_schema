import clickhouse_connect 
from type_mapping import create_all_schema
def create_tables(pg_host, pg_db, pg_user, pg_password, pg_port, ch_host, ch_port, ch_db, ch_username, ch_password):
    ch_client = clickhouse_connect.get_client(host=ch_host, port=ch_port, database=ch_db, username=ch_username, password=ch_password)
    # client = clickhouse_connect.get_client(host='localhost', port=8124, database='default_core', username='tit', password='26122004')
    all_schema = create_all_schema(pg_host, pg_db, pg_user, pg_password, pg_port)
    table_lst = ch_client.query(f"SELECT name FROM system.tables WHERE database = '{ch_db}';").result_rows
    schemas = all_schema[1]
    for schema in schemas:
        ch_client.command(schema)
        # print(schema)
    # print(table_lst)
    # s = str()
    # table_lst = all_schema[0]
    # for table in table_lst: 
        # ch_client.command(f"Truncate {table}")
        
        # print(table)
        # print(table[0])
    # for table in table_lst: 
    #     print(f"Select count(*) from {table[0]};")
if __name__ == "__main__":
    pg_host = "192.168.100.4"
    pg_db = "tendoo_prd_business"
    pg_user = "postgres"
    pg_password = "vdtadmin"
    pg_port = 5432

    ch_host='192.168.100.18'
    ch_port=8123
    ch_db='tendoo_prd_business_test_nifi'
    ch_username='default' 
    ch_password='tendoo@2025'

    create_tables(pg_host, pg_db, pg_user, pg_password, pg_port, ch_host, ch_port, ch_db, ch_username, ch_password)
