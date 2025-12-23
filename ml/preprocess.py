from sklearn.preprocessing import MinMaxScaler

FEATURE_COLUMNS = [
    "cpu", "memory", "disk",
    "bytes_sent", "bytes_recv",
    "packets_sent", "packets_recv",
    "process_count"
]

def preprocess(df):
    scaler = MinMaxScaler()
    X = scaler.fit_transform(df[FEATURE_COLUMNS])
    return X, scaler
