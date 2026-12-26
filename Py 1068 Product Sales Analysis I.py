# https://www.bilibili.com/video/BV1VY411b7Po?spm_id_from=333.788.player.player_end_recommend_autoplay&vd_source=eae2c885960bda71fb3bd248c305cdbf

import pandas as pd
import numpy as np

Sales = pd.DataFrame({'sale_id':[1,2,7], \
    'product_id':[100,100,200], \
    'year': [2008, 2009, 2011], \
    'quantity':[10,12,15], \
    'price': [5000, 5000, 9000]})

Product = pd.DataFrame({'product_id':[100,200,300], \
    'product_name':['Nokia', 'Apple','Samsung']})

Sales.merge(Product, how='left', on='product_id')[['product_name','year','price']]
