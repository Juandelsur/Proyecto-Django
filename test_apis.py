#!/usr/bin/env python3
"""
Script para probar las APIs del sistema de taller mecánico.
Ejecuta: python3 test_apis.py
"""

import requests
import json
import sys

BASE_URL = "http://127.0.0.1:8001"

def test_api(endpoint, description):
    """Prueba un endpoint de la API"""
    print(f"\n🔍 {description}")
    print(f"📡 GET {BASE_URL}{endpoint}")
    print("-" * 50)
    
    try:
        response = requests.get(f"{BASE_URL}{endpoint}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Status: {response.status_code}")
            print(f"📄 Response:")
            print(json.dumps(data, indent=2, ensure_ascii=False))
        else:
            print(f"❌ Error: {response.status_code}")
            print(f"📄 Response: {response.text}")
    except requests.exceptions.ConnectionError:
        print("❌ Error: No se puede conectar al servidor.")
        print("💡 Asegúrate de que el servidor esté corriendo: python3 manage.py runserver")
        return False
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        return False
    
    return True

def main():
    print("🚗 Probando APIs del Sistema de Taller Mecánico")
    print("=" * 60)
    
    # Lista de endpoints para probar
    endpoints = [
        ("/api/estadisticas/", "Estadísticas Generales"),
        ("/api/mecanicos/", "Lista de Mecánicos"),
        ("/api/mecanicos/?activo=true", "Mecánicos Activos"),
        ("/api/mecanicos/?especialidad=Motor", "Mecánicos - Especialidad Motor"),
        ("/api/vehiculos/", "Lista de Vehículos"),
        ("/api/vehiculos/?search=ABC", "Búsqueda de Vehículos"),
        ("/api/procedimientos/", "Lista de Procedimientos"),
        ("/api/procedimientos/?completado=false", "Procedimientos En Proceso"),
        ("/api/mecanicos/1/", "Detalle Mecánico ID 1"),
        ("/api/vehiculos/1/", "Detalle Vehículo ID 1"),
        ("/api/procedimientos/1/", "Detalle Procedimiento ID 1"),
    ]
    
    success_count = 0
    total_count = len(endpoints)
    
    for endpoint, description in endpoints:
        if test_api(endpoint, description):
            success_count += 1
        
        # Pausa entre requests
        input("\n⏸️  Presiona Enter para continuar...")
    
    print("\n" + "=" * 60)
    print(f"📊 Resumen: {success_count}/{total_count} APIs funcionando correctamente")
    
    if success_count == total_count:
        print("🎉 ¡Todas las APIs están funcionando perfectamente!")
    else:
        print("⚠️  Algunas APIs tienen problemas. Revisa los errores arriba.")
    
    print("\n💡 Consejos:")
    print("- Panel Admin: http://127.0.0.1:8001/admin/")
    print("- Usuario: admin")
    print("- Contraseña: TallerMecanico2024!")

if __name__ == "__main__":
    main()
