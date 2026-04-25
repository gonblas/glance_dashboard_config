#!/usr/bin/env python3
import speedtest
import json
import datetime
import sys

try:
    print("🚀 Ejecutando speedtest...", file=sys.stderr)
    st = speedtest.Speedtest()
    
    print("🔍 Buscando mejor servidor...", file=sys.stderr)
    st.get_best_server()
    
    print("📊 Midiendo descarga...", file=sys.stderr)
    download = st.download() / 1_000_000
    
    print("📤 Midiendo carga...", file=sys.stderr)
    upload = st.upload() / 1_000_000
    
    print("📡 Midiendo ping...", file=sys.stderr)
    ping = st.results.ping
    
    results = {
        'download': round(download, 2),
        'upload': round(upload, 2),
        'ping': round(ping, 2),
        'timestamp': datetime.datetime.now().isoformat(),
        'status': 'success'
    }
    
    with open('/speedtest/results.json', 'w') as f:
        json.dump(results, f)
    
    print(f"✅ Test completado: {download:.2f} Mbps down, {upload:.2f} Mbps up, {ping:.2f} ms ping", file=sys.stderr)
    
except Exception as e:
    print(f"❌ Error en speedtest: {e}", file=sys.stderr)
    error_result = {
        'status': 'error',
        'error': str(e),
        'timestamp': datetime.datetime.now().isoformat()
    }
    try:
        with open('/speedtest/results.json', 'w') as f:
            json.dump(error_result, f)
    except:
        pass
