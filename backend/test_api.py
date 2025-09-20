#!/usr/bin/env python3
"""
Script de teste para a API do Doc Archive
"""

import requests
import json
import os

# Configuração
BASE_URL = "http://localhost:5000/api"

def test_health():
    """Testa o endpoint de saúde"""
    print("🔍 Testando endpoint de saúde...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Status: {response.status_code}")
        print(f"Resposta: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False

def test_list_documents():
    """Testa a listagem de documentos"""
    print("\n📋 Testando listagem de documentos...")
    try:
        response = requests.get(f"{BASE_URL}/documents")
        print(f"Status: {response.status_code}")
        data = response.json()
        print(f"Documentos encontrados: {len(data.get('documents', []))}")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False

def test_search():
    """Testa a busca de documentos"""
    print("\n🔍 Testando busca de documentos...")
    try:
        response = requests.get(f"{BASE_URL}/search?q=test")
        print(f"Status: {response.status_code}")
        data = response.json()
        print(f"Resultados da busca: {len(data.get('documents', []))}")
        return response.status_code == 200
    except Exception as e:
        print(f"❌ Erro: {e}")
        return False

def main():
    """Executa todos os testes"""
    print("🚀 Iniciando testes da API Doc Archive\n")
    
    tests = [
        ("Health Check", test_health),
        ("Listar Documentos", test_list_documents),
        ("Buscar Documentos", test_search)
    ]
    
    results = []
    for test_name, test_func in tests:
        success = test_func()
        results.append((test_name, success))
        print("✅ Sucesso" if success else "❌ Falhou")
    
    print("\n📊 Resumo dos Testes:")
    for test_name, success in results:
        status = "✅" if success else "❌"
        print(f"{status} {test_name}")
    
    passed = sum(1 for _, success in results if success)
    total = len(results)
    print(f"\n🎯 Resultado: {passed}/{total} testes passaram")

if __name__ == "__main__":
    main()
