import psycopg2
import pandas as pd

conn = psycopg2.connect(user='postgres', password='xxXX1234', host='127.0.0.1', port = '5432')

#cur=conn.cursor()

df = pd.read_sql('''
SELECT
    --security_rules.id,
    security_rules.position,
    security_rules.enabled,
    security_rules.action,
    security_rules.name AS rules_name,
    

  STRING_AGG(
        CASE WHEN security_rules_objects.attribute = 'srcZone' THEN objects.name END,
        ', ' ORDER BY objects.name
    ) AS src_zones,
  
  STRING_AGG(
        CASE WHEN security_rules_objects.attribute = 'srcAddr' THEN 
            COALESCE(objects.name, addresses.display_value)
        END,
        ', ' ORDER BY COALESCE(objects.name, addresses.display_value)
    ) AS src_addresses,
                 

    STRING_AGG(
        CASE WHEN security_rules_objects.attribute = 'dstZone' THEN objects.name END,
        ', ' ORDER BY objects.name
    ) AS dst_zones,
    STRING_AGG(
        CASE WHEN security_rules_objects.attribute = 'dstAddr' THEN 
            COALESCE(objects.name, addresses.display_value)
        END,
        ', ' ORDER BY COALESCE(objects.name, addresses.display_value)
    ) AS dst_addresses,


    STRING_AGG(
        CASE WHEN security_rules_objects.attribute = 'service' THEN objects.name END,
        ', ' ORDER BY objects.name
    ) AS services,
    STRING_AGG(
        CASE WHEN security_rules_objects.attribute = 'application' THEN objects.name END,
        ', ' ORDER BY objects.name
    ) AS application,
	  STRING_AGG(
        CASE WHEN security_rules_objects.attribute = 'urlCategory' THEN objects.name END,
        ', ' ORDER BY objects.name
    ) AS urlCategory,

    ips_profile.name AS IPS,   
	antivirus_profiles.name AS AV,
    security_rules.log_mode,
                 
    -- pre/post в df потом выведем отдельные таблицы и дропнем
    rules_groups.precedence,  

    -- Группы
    device_groups.name AS group_name

FROM 
    public.security_rules
LEFT JOIN 
-- pre / post
    public.rules_groups 
    ON security_rules.rules_group_id = rules_groups.id
LEFT JOIN 
-- имя ips
    ips_profile
    ON security_rules.ips_profile_id = ips_profile.id
LEFT JOIN 
-- имя av
    antivirus_profiles
    ON security_rules.av_profile_id = antivirus_profiles.id
LEFT JOIN 
-- какие объеты к какому правилу
    public.security_rules_objects 
    ON security_rules.id = security_rules_objects.rule_id
LEFT JOIN 
-- именя объектов
    objects 
    ON security_rules_objects.object_id = objects.id
LEFT JOIN 
-- адресса 
    public.addresses 
    ON security_rules_objects.object_id = addresses.object_id
LEFT JOIN 
-- группы девайсов 
    device_groups
    ON rules_groups.device_group_id = device_groups.id
                 

GROUP BY
    security_rules.id,
    security_rules.position,
    security_rules.name,
    security_rules.action,
    security_rules.log_mode,
    security_rules.enabled,
    rules_groups.precedence,
    device_groups.name,
    ips_profile.name,
	antivirus_profiles.name
	
order by  security_rules.position;''', conn)


## проще в exel отфильтровать
# df[df["precedence"] == 'post'].to_csv('csv_post.csv', index=False)
# df[df["precedence"] == 'pre'].to_csv('csv_pre.csv', index=False)



df.to_html('output.html', index=False)
df.to_csv('output.csv', index=False)


#### поменять запятые на \n 
# df['src_zones'] = df['src_zones'].apply(lambda x: '\n'.join(x.split(',')) if isinstance(x, str) and ',' in x else x)
# df['src_addresses'] = df['src_addresses'].apply(lambda x: '\n'.join(x.split(',')) if isinstance(x, str) and ',' in x else x)
# df['dst_addresses'] = df['dst_addresses'].apply(lambda x: '\n'.join(x.split(',')) if isinstance(x, str) and ',' in x else x)
# df['dst_zones'] = df['dst_zones'].apply(lambda x: '\n'.join(x.split(',')) if isinstance(x, str) and ',' in x else x)
# df['dst_addresses'] = df['dst_addresses'].apply(lambda x: '\n'.join(x.split(',')) if isinstance(x, str) and ',' in x else x)
# df['services'] = df['services'].apply(lambda x: '\n'.join(x.split(',')) if isinstance(x, str) and ',' in x else x)
# df['application'] = df['application'].apply(lambda x: '\n'.join(x.split(',')) if isinstance(x, str) and ',' in x else x)
# df['urlcategory'] = df['urlcategory'].apply(lambda x: '\n'.join(x.split(',')) if isinstance(x, str) and ',' in x else x)
# df.to_excel('output.xlsx', index=False)


