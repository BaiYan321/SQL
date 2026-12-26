# https://www.bilibili.com/video/BV1VY411b7Po?spm_id_from=333.788.player.player_end_recommend_autoplay&vd_source=eae2c885960bda71fb3bd248c305cdbf

import pandas as pd
import numpy as np

Customer = pd.DataFrame({'customer_id':[1,2,3,3,1], \
    'product_key':[5,6,5,6,6]})

Product = pd.DataFrame({'product_key':[5,6]})

Customer['product_number'] = Customer.groupby('customer_id')['product_key'].transform('nunique')
res = Customer[Customer['product_number'] == Product['product_key'].nunique()]
res[['customer_id']].drop_duplicates()