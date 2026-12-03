#!/bin/bash
# Re-creates the whole database from scratch inside the Oracle Docker container and captures the output of every script
cd "$(dirname "$0")/../sql"
docker cp . oradb:/tmp/sql >/dev/null; docker exec -u root oradb chmod -R 755 /tmp/sql
echo "@/tmp/sql/99_drop_all_tables.sql" | docker exec -i oradb sqlplus -s bookstore/Book123@FREEPDB1 >/dev/null
run(){ printf 'SET TERMOUT OFF\n@/tmp/sql/00_settings.sql\nSET TERMOUT ON\nSET ECHO ON\n@/tmp/sql/%s\nexit\n' "$1" | docker exec -i oradb sqlplus -L bookstore/Book123@FREEPDB1 | expand; }
mkdir -p ../out; rm -f ../out/*
for f in 01_create 01b_describe 02a_insert_publisher_customer 02b_insert_books 02c_insert_purchase 02d_select_all 03_update 04_alter 05_delete 06_select 07_join; do run $f.sql > ../out/$f.txt; done
python3 ../build/clean.py ../out
