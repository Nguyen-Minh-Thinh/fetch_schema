import re
from postgresql_get_data_type import get_connection, get_table_names


def create_all_schema(host, database, user, password, port):
    # pg_conn = get_connection("10.8.0.2", "tendoo_prd_orders", "postgres", "", 5432)
    pg_conn = get_connection(host, database, user, password, port)
    table_names = get_table_names(pg_conn)


    curr = pg_conn.cursor()

    dict = {
        "character varying": "String",
        "timestamp without time zone": "DateTime64(3)",
        "jsonb": "String",
        "text": "String",
        "date": "Date32",
        "character": "String",
        "uuid": "UUID",
        "USER-DEFINED": "String",
        "bigint": "Int8",
        "timestamp with time zone": "DateTime64(3,'UTC')" ,
        "integer": "Int8",
        "boolean": "Bool",
        "double precision": "Float32"
    }

    all_schema = list()
    table_lst = list()
    for table_name in table_names:
        if table_name[0][0] != '_':
            # break
            curr.execute(f"""
                SELECT data_type, column_name, is_nullable 
                FROM information_schema.columns
                WHERE table_name = '{table_name[0]}';
            """)
            col_schema_lst = list()
            temp_lst = curr.fetchall()
            table_schema = f"CREATE TABLE IF NOT EXISTS {table_name[0]} ON CLUSTER tendoo_dwh\n" + "(\n\t"
            id_flag = False
            updated_at_flag = False 
            for val in temp_lst:
                if val[0] in dict:
                    dtype = dict[val[0]]
                else:
                    dtype = "String"
                    
                if val[1]=='id':
                    id_flag = True
                    s = f"{val[1]} {dtype}"
                else:
                    if val[1]=='updated_at':
                        updated_at_flag = True

                    if val[2] == 'YES':
                        is_nullable = "Nullable"
                    else:
                        is_nullable = str()
                    if is_nullable:
                        s = f"{val[1]} {is_nullable}({dtype})"
                    else:
                        s = f"{val[1]} {dtype}"
                col_schema_lst.append(s)
            table_schema += ",\n\t".join(col_schema_lst)
            table_schema += "\n)"
            if id_flag and updated_at_flag:
                table_lst.append(table_name[0])
                table_schema += f"""\nENGINE = ReplicatedMergeTree('/clickhouse/tables/tendoo_dwh/{table_name[0]}/{{shard}}', '{{replica}}')\nORDER BY id"""
                all_schema.append(table_schema)

    # return all_schema
    return (table_lst, all_schema)

if __name__ == "__main__":
    result = create_all_schema("192.168.100.4", "tendoo_prd_warehouse", "postgres", "vdtadmin", 5432)
    for val in result[0]:
        print(val)
    # for val in all_schema:
    #     print(val,"\n")
# print("\n".join(table_lst))


