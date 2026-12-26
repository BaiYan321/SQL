# https://www.bilibili.com/video/BV1VY411b7Po?spm_id_from=333.788.player.player_end_recommend_autoplay&vd_source=eae2c885960bda71fb3bd248c305cdbf

import pandas as pd
import numpy as np

Point = pd.DataFrame({'x':[-1, 0, 2]})

Point2 = Point.merge(Point, how="cross", suffixes=('_1','_2'))
Point2['dis'] = (Point2['x_1'] - Point2['x_2']).abs()
result = Point2(Point2['dis'] !=0).min()
