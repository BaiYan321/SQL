# https://www.bilibili.com/video/BV1VY411b7Po?spm_id_from=333.788.player.player_end_recommend_autoplay&vd_source=eae2c885960bda71fb3bd248c305cdbf

import pandas as pd
import numpy as np

Product = pd.DataFrame({'project_id':[1, 2, 3], \
    'employee_name':['S8', 'G4', ' iPhone'], \
    'unit_price':[1000, 800, 1400]})
Sales = pd.DataFrame({'seller_id':[1,1,2,3], \
    'product_id':[1,2,2,3], \
    'buyer_id': [1,2,3,4], \
    'sale_date':['2019-01-21','2019-02-17', '2019-06-02', '2019-05-13'], \
    'quantity':[2,1,1,2], \
    'price': [2000, 800, 800, 2000]})

total = Sales.merge(Product, how='left', on='product_id')[['buyer_id', 'product_name']]
total[(total['buyer_id'].isin(total[total['product_name']=='S8']['buyer_id']))&(~total['buyer_id'].isin(total[total['product_name']=='iPhone']['buyer_id']))][['buyer_id']]

# 改进版
total = sales.merge(product, how='left', on='product_id')[['buyer_id', 'product_name']]
s8 = total.loc[total['product_name'] == 'S8', 'buyer_id']
iphone = total.loc[total['product_name'] == 'iPhone', 'buyer_id']
total[total['buyer_id'].isin(s8) & ~total['buyer_id'].isin(iphone)][['buyer_id']].drop_duplicates()