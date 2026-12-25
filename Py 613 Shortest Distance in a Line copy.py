# https://www.bilibili.com/video/BV1VY411b7Po?spm_id_from=333.788.player.player_end_recommend_autoplay&vd_source=eae2c885960bda71fb3bd248c305cdbf

import pandas as pd
import numpy as np

Point2D = pd.DataFrame({'x':[-1, 0, -1], \
    'y':[-1, 0, -2]})

result =  Point2D.merge(Point2D, how = 'cross', suffixes=('_1', '_2'))
result['distance'] = ((result['x_1'] - result['x_2'])^2 + (result['y_1'] - result['y_2'])^2)^0.5
result[result['distance']!=0].min()