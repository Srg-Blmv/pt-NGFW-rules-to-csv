
Преобразования политик безопасноси  из бэкапа в csv/html
не резолвит объекты, выводит их имена.



```dump_file1``` - файл из архива с бекапом


```
# качаем контейнер 
docker pull postgres:17

# запускаем
docker run  --rm -e POSTGRES_PASSWORD=xxXX1234 --name psq -p 5432:5432 postgres:17

# Создаем роль
docker exec -i psq psql -U postgres -d postgres -c "CREATE ROLE ngfw;"

# Разворачиваем бэкап
cat dump_file1 | docker exec -i psq pg_restore -U postgres -d postgres     

# Создаем venv
python3 -m venv venv

# заходим в наш venv

source ./venv/bin/activate

# Ставим зависимости
pip install -r requirements.txt


# Запускаем
python3 main.py

```


**тестировал на 1.10.2**
