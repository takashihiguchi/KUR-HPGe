
def load_header(fpath):
    import datetime
    import pytz
    from parse import parse
    
    tz_jst = pytz.timezone('Asia/Tokyo')
    pattern = "Live Time,{:d},Real Time,{:d},Preset time,{:d},Dead Time,{:d},(%),Mode,PHA"

    dt1_jst = dt2_jst = None
    live_time = real_time = preset_time = dead_time = None


    with open(fpath, 'r') as f:
        for i in range(7):  # Assuming header is first 9 lines
            line = f.readline()
            # print (line.strip())

            if i==2: 
                dt2 = datetime.datetime.strptime(line.strip(), 'Report,%Y/%m/%d,%H:%M:%S')
                dt2_jst= tz_jst.localize(dt2)
                
            elif i==5:
                dt1 = datetime.datetime.strptime(line.strip(), 'Date,%Y/%m/%d,%H:%M:%S')
                dt1_jst= tz_jst.localize(dt1)

            elif i==6:
                result = parse(pattern, line.strip())
                
                if result:
                    live_time, real_time, preset_time, dead_time = result.fixed
                # print (live_time, real_time, preset_time, dead_time )

    return dt1_jst, dt2_jst, live_time, real_time, preset_time, dead_time

def load_data(fpath):
    import pandas as pd
    df = pd.read_csv(fpath, delimiter=',', skiprows=9, header=None, names=['chn', 'counts'])
    return df

def df_to_becquerel_spectrum(df,
                             counts_col='counts',
                             chn_col='chn',
                             live_time=None,
                             preset_time=None,
                             real_time=None,
                             date_time=None):
    """Convert a DataFrame to a becquerel Spectrum.

    Tries to construct a Spectrum from the counts array directly. If the
    installed becquerel version does not accept the in-memory constructor,
    writes a minimal IEC/ASC-like temporary file and calls
    `becquerel.Spectrum.from_file`.

    Args:
        df: pandas.DataFrame containing spectrum data.
        counts_col: name of column with counts (default 'counts').
        chn_col: name of column with channel numbers (default 'chn').
        live_time, preset_time, real_time: optional metadata ints.
        date_time: optional datetime.datetime for header; defaults to now.

    Returns:
        A `becquerel.core.spectrum.Spectrum` instance.
    """
    import becquerel as bq

    # extract counts and channels robustly
    if counts_col in df.columns:
        counts = df[counts_col].to_numpy()
    else:
        counts = df.iloc[:, 1].to_numpy()

    if chn_col in df.columns:
        chn = df[chn_col].to_numpy()
    else:
        chn = np.arange(len(counts))

    # Try direct construction (several becquerel versions differ)
    try:
        # common simple constructor
        try:
            spec = bq.Spectrum(counts)
        except Exception:
            # try keyword alternatives
            try:
                spec = bq.Spectrum(counts=counts)
            except Exception:
                spec = bq.Spectrum(data=counts)
        return spec
    except Exception:
        # fallback: write a minimal temporary IEC/ASC-like file
        if date_time is None:
            date_time = datetime.datetime.now()
        date_str = date_time.strftime('%Y/%m/%d')
        time_str = date_time.strftime('%H:%M:%S')

        header_lines = [
            f'Report,{date_str},{time_str}\n',
            f'Date,{date_str},{time_str}\n',
            'SourceName,UserFile\n',
            'Detector,Unknown\n',
            f'Live Time,{live_time or 0},Real Time,{real_time or 0},Preset time,{preset_time or 0},Dead Time,0,(%),Mode,PHA\n',
            '\n',
            '\n',
            '\n',
            '\n',
        ]

        tmpname = None
        try:
            with tempfile.NamedTemporaryFile('w', delete=False, suffix='.asc') as tf:
                tmpname = tf.name
                tf.writelines(header_lines)
                for ch, cnt in zip(chn, counts):
                    tf.write(f"{int(ch)},{int(cnt)}\n")

            spec = bq.Spectrum.from_file(tmpname)
            return spec
        finally:
            try:
                if tmpname and os.path.exists(tmpname):
                    os.remove(tmpname)
            except Exception:
                pass


def search_max(x, y, x_a, x_start, x_end):
    id_range = np.where((x > x_start) & (x < x_end))
    idx = np.argmax(y[id_range])
    x_max = x[id_range][idx]
    y_max = y[id_range][idx]
    return x_max, y_max, x_a[idx+id_range[0][0]], (idx+id_range[0][0])
    df = pd.read_csv(fpath, skiprows=9, sep=',', header=None, names=['ch', 'count'])
    return df
            

def df_to_becquerel_spectrum(df,
                             counts_col='counts',
                             chn_col='chn',
                             live_time=None,
                             preset_time=None,
                             real_time=None,
                             date_time=None):
    """Convert a DataFrame to a becquerel Spectrum.

    Tries to construct a Spectrum from the counts array directly. If the
    installed becquerel version does not accept the in-memory constructor,
    writes a minimal IEC/ASC-like temporary file and calls
    `becquerel.Spectrum.from_file`.

    Args:
        df: pandas.DataFrame containing spectrum data.
        counts_col: name of column with counts (default 'counts').
        chn_col: name of column with channel numbers (default 'chn').
        live_time, preset_time, real_time: optional metadata ints.
        date_time: optional datetime.datetime for header; defaults to now.

    Returns:
        A `becquerel.core.spectrum.Spectrum` instance.
    """
    import becquerel as bq
    import numpy as np
    import tempfile
    import os
    import datetime
    import scipy
    import pandas as pd

    # extract counts and channels robustly
    if counts_col in df.columns:
        counts = df[counts_col].to_numpy()
    else:
        counts = df.iloc[:, 1].to_numpy()

    if chn_col in df.columns:
        chn = df[chn_col].to_numpy()
    else:
        chn = np.arange(len(counts))

    # Try direct construction (several becquerel versions differ)
    try:
        # common simple constructor
        try:
            spec = bq.Spectrum(counts)
        except Exception:
            # try keyword alternatives
            try:
                spec = bq.Spectrum(counts=counts)
            except Exception:
                spec = bq.Spectrum(data=counts)
        return spec
    except Exception:
        # fallback: write a minimal temporary IEC/ASC-like file
        if date_time is None:
            date_time = datetime.datetime.now()
        date_str = date_time.strftime('%Y/%m/%d')
        time_str = date_time.strftime('%H:%M:%S')

        header_lines = [
            f'Report,{date_str},{time_str}\n',
            f'Date,{date_str},{time_str}\n',
            'SourceName,UserFile\n',
            'Detector,Unknown\n',
            f'Live Time,{live_time or 0},Real Time,{real_time or 0},Preset time,{preset_time or 0},Dead Time,0,(%),Mode,PHA\n',
            '\n',
            '\n',
            '\n',
            '\n',
        ]

        tmpname = None
        try:
            with tempfile.NamedTemporaryFile('w', delete=False, suffix='.asc') as tf:
                tmpname = tf.name
                tf.writelines(header_lines)
                for ch, cnt in zip(chn, counts):
                    tf.write(f"{int(ch)},{int(cnt)}\n")

            spec = bq.Spectrum.from_file(tmpname)
            return spec
        finally:
            try:
                if tmpname and os.path.exists(tmpname):
                    os.remove(tmpname)
            except Exception:
                pass


def search_max(x, y, x_a, x_start, x_end):
    id_range = np.where((x > x_start) & (x < x_end))
    idx = np.argmax(y[id_range])
    x_max = x[id_range][idx]
    y_max = y[id_range][idx]
    return x_max, y_max, x_a[idx+id_range[0][0]], (idx+id_range[0][0])