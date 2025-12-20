from csp import CSP, backtracking_search

def different_values_constraint(A, a, B, b):
    """Constraint yang memastikan variabel A dan B memiliki nilai yang berbeda."""
    return a != b

def create_map_coloring_csp():    
    # 1. Definisikan Variabel (Kecamatan)
    variables = [
        'Dramaga', 'Ciampea', 'Tenjolaya', 'Cibungbulang', 'Pamijahan', 
        'Leuwiliang', 'Leuwisadeng', 'Nanggung', 'Sukajaya', 'Cigudeg', 
        'Jasinga', 'Rumpin', 'Parung Panjang', 'Tenjo'
    ]
    
    # 2. Definisikan Domain (Pilihan Warna)
    domains = {var: ['Merah', 'Hijau', 'Biru', 'Kuning'] for var in variables}
    
    # 3. Definisi Graph
    neighbors = {
        'Dramaga': ['Ciampea', 'Tenjolaya'],
        'Ciampea': ['Dramaga', 'Tenjolaya', 'Cibungbulang', 'Pamijahan'],
        'Tenjolaya': ['Dramaga', 'Ciampea', 'Cibungbulang', 'Pamijahan'],
        'Cibungbulang': ['Ciampea', 'Tenjolaya', 'Pamijahan', 'Leuwiliang', 'Rumpin'],
        'Pamijahan': ['Ciampea', 'Tenjolaya', 'Cibungbulang', 'Leuwiliang'],
        'Leuwiliang': ['Cibungbulang', 'Pamijahan', 'Leuwisadeng', 'Nanggung', 'Rumpin'],
        'Rumpin': ['Cibungbulang', 'Leuwiliang', 'Cigudeg', 'Parung Panjang', 'Leuwisadeng'],
        'Leuwisadeng': ['Leuwiliang', 'Nanggung', 'Cigudeg', 'Rumpin'],
        'Nanggung': ['Leuwiliang', 'Leuwisadeng', 'Sukajaya', 'Cigudeg'],
        'Sukajaya': ['Nanggung', 'Cigudeg', 'Jasinga'],
        'Tenjo': ['Parung Panjang', 'Jasinga', 'Cigudeg'],
        'Parung Panjang': ['Rumpin', 'Cigudeg', 'Tenjo'],
        'Jasinga': ['Sukajaya', 'Cigudeg', 'Tenjo'],
        'Cigudeg': ['Rumpin', 'Parung Panjang', 'Tenjo', 'Jasinga', 'Sukajaya', 'Nanggung', 'Leuwisadeng']
    }
    
    map_csp = CSP(variables, domains, neighbors, different_values_constraint)
    
    return map_csp

if __name__ == '__main__':
    bogor_barat_map = create_map_coloring_csp()
    
    solution = backtracking_search(bogor_barat_map)
    
    if solution:
        print("Solusi CSP:")
        for kecamatan in sorted(solution.keys()):
            print(f"- {kecamatan}: {solution[kecamatan]}")
    else:
        print("Tidak ditemukan solusi untuk CSP.")