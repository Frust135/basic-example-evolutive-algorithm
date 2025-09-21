import random
import string
import os

# --- Variables globales (se configurarán al inicio) ---
TARGET = ""
POPULATION_SIZE = 0
MUTATION_RATE = 0.0
GENERATIONS = 1000

# --- Configuración de presentación ---
DETAILED_GENERATIONS = 1  # Mostrar detalles completos hasta esta generación
SHOW_EXAMPLE_EVERY = 100     # En modo rápido, mostrar ejemplo cada N generaciones

# --- Función para configurar parámetros ---
def configurar_parametros():
    """Solicita al usuario los parámetros del algoritmo evolutivo."""
    global TARGET, POPULATION_SIZE, MUTATION_RATE
    
    clear_screen()
    print_separator("CONFIGURACIÓN DE PARÁMETROS", "⚙️", 60)
    print(f"\n{Colors.BOLD}🎯 Configura los parámetros del algoritmo:{Colors.ENDC}")
    print("(Presiona Enter para usar valores por defecto)\n")
    
    # Solicitar TARGET
    target_input = input(f"📝 Cadena objetivo (HELLO WORLD): ").strip().upper()
    TARGET = target_input if target_input else "HELLO WORLD"
    
    # Solicitar POPULATION_SIZE
    while True:
        try:
            pop_input = input(f"👥 Tamaño de población (20): ").strip()
            if not pop_input:
                POPULATION_SIZE = 20
                break
            pop_size = int(pop_input)
            if pop_size > 0:
                POPULATION_SIZE = pop_size
                break
            else:
                print(f"{Colors.FAIL}⚠️  Debe ser mayor que 0{Colors.ENDC}")
        except ValueError:
            print(f"{Colors.FAIL}⚠️  Debe ser un número entero{Colors.ENDC}")
    
    # Solicitar MUTATION_RATE
    while True:
        try:
            mut_input = input(f"🧬 Tasa de mutación 0-1 (0.05): ").strip()
            if not mut_input:
                MUTATION_RATE = 0.05
                break
            mut_rate = float(mut_input)
            if 0 <= mut_rate <= 1:
                MUTATION_RATE = mut_rate
                break
            else:
                print(f"{Colors.FAIL}⚠️  Debe estar entre 0 y 1{Colors.ENDC}")
        except ValueError:
            print(f"{Colors.FAIL}⚠️  Debe ser un número decimal{Colors.ENDC}")
    
    # Mostrar configuración
    clear_screen()
    print_separator("CONFIGURACIÓN LISTA", "✅", 60)
    print(f"\n{Colors.BOLD}📋 Parámetros configurados:{Colors.ENDC}")
    print(f"🎯 Objetivo: {Colors.BOLD}{TARGET}{Colors.ENDC}")
    print(f"👥 Población: {Colors.BOLD}{POPULATION_SIZE}{Colors.ENDC} individuos")
    print(f"🧬 Mutación: {Colors.BOLD}{MUTATION_RATE*100:.1f}%{Colors.ENDC}")
    input(f"\n{Colors.OKCYAN}[Presiona Enter para comenzar...]{Colors.ENDC}")

# --- Colores para hacer output más visual ---
class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

# --- Funciones de presentación ---
def clear_screen():
    """Limpia la pantalla de la consola."""
    os.system('clear' if os.name == 'posix' else 'cls')

def print_separator(title="", char="=", length=60):
    """Imprime un separador visual con título opcional."""
    if title:
        padding = (length - len(title) - 2) // 2
        separator = char * padding + f" {title} " + char * padding
        if len(separator) < length:
            separator += char
    else:
        separator = char * length
    print(f"{Colors.BOLD}{Colors.HEADER}{separator}{Colors.ENDC}")

def wait_and_clear(message="Presiona Enter para continuar..."):
    """Espera input del usuario y limpia la pantalla."""
    input(f"{Colors.OKCYAN}[{message}]{Colors.ENDC}")
    clear_screen()

# --- Funciones auxiliares ---
def random_individual(length):
    """Genera un individuo (cadena aleatoria)."""
    return ''.join(random.choice(string.ascii_uppercase + " ") for _ in range(length))

def fitness(individual):
    """Evalúa qué tan cerca está el individuo del objetivo."""
    score = sum(1 for a, b in zip(individual, TARGET) if a == b)
    return score

def visualize_fitness(individual, show_details=False):
    """Muestra visualmente el fitness comparando con el objetivo."""
    if show_details:
        print(f"    {Colors.OKCYAN}Comparando:{Colors.ENDC}")
        print(f"    Objetivo: {Colors.BOLD}{TARGET}{Colors.ENDC}")
        print(f"    Individuo: {Colors.BOLD}", end="")
        for i, (char_ind, char_target) in enumerate(zip(individual, TARGET)):
            if char_ind == char_target:
                print(f"{Colors.OKGREEN}{char_ind}{Colors.ENDC}", end="")
            else:
                print(f"{Colors.FAIL}{char_ind}{Colors.ENDC}", end="")
        print()
        score = fitness(individual)
        print(f"    {Colors.WARNING}Fitness: {score}/{len(TARGET)}{Colors.ENDC}")
        return score
    return fitness(individual)

def mutate(individual, show_process=False):
    """Mutación: cambia un carácter aleatoriamente con cierta probabilidad."""
    if show_process:
        print(f"  {Colors.HEADER}🧬 PROCESO DE MUTACIÓN{Colors.ENDC}")
        print(f"  Original: {Colors.BOLD}{individual}{Colors.ENDC}")
        print(f"  Tasa de mutación: {MUTATION_RATE*100}%")
    
    new_chars = []
    mutations_made = []
    
    for i, char in enumerate(individual):
        if random.random() < MUTATION_RATE:
            new_char = random.choice(string.ascii_uppercase + " ")
            new_chars.append(new_char)
            mutations_made.append((i, char, new_char))
            if show_process:
                print(f"  ⚡ Mutación en posición {i}: '{char}' → '{new_char}'")
        else:
            new_chars.append(char)
    
    result = ''.join(new_chars)
    
    if show_process:
        if mutations_made:
            print(f"  Mutado:   {Colors.BOLD}", end="")
            for i, char in enumerate(result):
                if any(pos == i for pos, _, _ in mutations_made):
                    print(f"{Colors.WARNING}{char}{Colors.ENDC}", end="")
                else:
                    print(f"{Colors.BOLD}{char}{Colors.ENDC}", end="")
            print()
        else:
            print(f"  {Colors.OKCYAN}No se produjeron mutaciones{Colors.ENDC}")
        input(f"    {Colors.OKCYAN}[Presiona Enter para continuar...]{Colors.ENDC}")
    
    return result

def crossover(parent1, parent2, show_process=False):
    """Cruza dos padres para producir un hijo."""
    if show_process:
        print(f"  {Colors.HEADER}🧬 PROCESO DE CROSSOVER{Colors.ENDC}")
        print(f"  Padre 1:  {Colors.BOLD}{parent1}{Colors.ENDC}")
        print(f"  Padre 2:  {Colors.BOLD}{parent2}{Colors.ENDC}")
    
    idx = random.randint(1, len(parent1)-1)  # Evitar corte en posición 0
    result = parent1[:idx] + parent2[idx:]
    
    if show_process:
        print(f"  Punto de corte: posición {idx}")
        print(f"  Hijo:     {Colors.BOLD}", end="")
        for i, char in enumerate(result):
            if i < idx:
                print(f"{Colors.OKGREEN}{char}{Colors.ENDC}", end="")  # Del padre 1
            else:
                print(f"{Colors.OKBLUE}{char}{Colors.ENDC}", end="")   # Del padre 2
        print()
        print(f"  {Colors.OKCYAN}(Verde=Padre1, Azul=Padre2){Colors.ENDC}")
        input(f"    {Colors.OKCYAN}[Presiona Enter para continuar...]{Colors.ENDC}")
    
    return result

# --- Algoritmo Evolutivo ---
def genetic_algorithm():
    clear_screen()
    print_separator("ALGORITMO EVOLUTIVO - DEMO EDUCATIVA", "🧬", 60)
    print(f"\n{Colors.BOLD}🎯 Objetivo: {TARGET}{Colors.ENDC}")
    print(f"👥 Población: {POPULATION_SIZE} individuos")
    print(f"🧬 Tasa de mutación: {MUTATION_RATE*100}%")
    wait_and_clear("Presiona Enter para comenzar con la población inicial...")
    
    # Población inicial
    print_separator("GENERANDO POBLACIÓN INICIAL", "🌱", 60)
    population = [random_individual(len(TARGET)) for _ in range(POPULATION_SIZE)]

    print(f"\n📋 Todos los {POPULATION_SIZE} individuos aleatorios:")
    for i, ind in enumerate(population):
        print(f"  Individuo {i+1:2d}: {ind}")
    wait_and_clear("Presiona Enter para comenzar la evolución...")
    
    for generation in range(GENERATIONS):
        # Determinar si mostrar detalles completos o ejemplos periódicos
        show_detailed = generation < DETAILED_GENERATIONS
        show_example = generation >= DETAILED_GENERATIONS and generation % SHOW_EXAMPLE_EVERY == 0
        
        if show_detailed or show_example:
            print_separator(f"GENERACIÓN {generation}", "⚡", 60)
        
        # === EVALUACIÓN ===
        if show_detailed or show_example:
            print(f"\n{Colors.HEADER}📊 FASE DE EVALUACIÓN (FITNESS){Colors.ENDC}")
        scored = []
        for individual in population:
            score = fitness(individual)
            scored.append((individual, score))
        
        scored.sort(key=lambda x: x[1], reverse=True)  # Ordenar por fitness
        best_individual, best_score = scored[0]
        worst_individual, worst_score = scored[-1]
        
        if show_detailed:
            print(f"Mejor individuo:  {Colors.OKGREEN}{best_individual}{Colors.ENDC} (fitness={best_score})")
            print(f"Peor individuo:   {Colors.FAIL}{worst_individual}{Colors.ENDC} (fitness={worst_score})")
            
            # Mostrar distribución de fitness
            fitness_counts = {}
            for _, score in scored:
                fitness_counts[score] = fitness_counts.get(score, 0) + 1
            
            print("📊 Distribución de fitness:")
            for score in sorted(fitness_counts.keys(), reverse=True):
                count = fitness_counts[score]
                bar = "█" * min(count, 20)  # Limitar longitud de barra
                print(f"  Fitness {score:2d}: {bar} ({count} individuos)")
            
            wait_and_clear("Presiona Enter para continuar con la selección...")
        elif show_example:
            print(f"Mejor individuo:  {Colors.OKGREEN}{best_individual}{Colors.ENDC} (fitness={best_score})")
            wait_and_clear("Presiona Enter para ver un ejemplo de esta generación...")
        else:
            # Modo rápido - activar después de las generaciones detalladas
            if generation == DETAILED_GENERATIONS + 1:
                clear_screen()
                print_separator("MODO RÁPIDO ACTIVADO", "🚀", 60)
                print(f"\n⚡ Acelerando evolución...")
                print(f"📊 Se mostrará un ejemplo cada {SHOW_EXAMPLE_EVERY} generaciones")
                print(f"🎯 Próximo ejemplo en la generación {((generation // SHOW_EXAMPLE_EVERY) + 1) * SHOW_EXAMPLE_EVERY}")
                wait_and_clear("Presiona Enter para continuar...")
            
            # Mostrar progreso cada 10 generaciones (solo cuando no hay ejemplo)
            if generation % 10 == 0 and not show_example:
                print(f"Gen {generation:3d}: {Colors.OKGREEN}{best_individual}{Colors.ENDC} (fitness={best_score})")

        # Si encontramos la solución perfecta, paramos
        if best_score == len(TARGET):
            clear_screen()
            print_separator("¡SOLUCIÓN ENCONTRADA!", "🎉", 60)
            print(f"\n🏆 Generación: {generation}")
            print(f"✅ Solución: {Colors.BOLD}{Colors.OKGREEN}{best_individual}{Colors.ENDC}")
            print(f"\n{Colors.OKGREEN}El algoritmo evolutivo ha encontrado la solución perfecta!{Colors.ENDC}")
            break

        # === SELECCIÓN ===
        if show_detailed:
            print_separator("FASE DE SELECCIÓN", "🎯", 60)
            survivors = [ind for ind, score in scored[:POPULATION_SIZE // 2]]
            print(f"\n🔄 Seleccionando los mejores {len(survivors)} individuos como supervivientes:")
            
            print(f"\n🏆 Todos los {len(survivors)} supervivientes:")
            for i, (ind, score) in enumerate(scored[:len(survivors)]):
                print(f"  {i+1:2d}. {Colors.OKGREEN}{ind}{Colors.ENDC} (fitness={score})")
            wait_and_clear("Presiona Enter para continuar con la reproducción...")
        elif show_example:
            print_separator("FASE DE SELECCIÓN", "🎯", 60)
            survivors = [ind for ind, score in scored[:POPULATION_SIZE // 2]]
            print(f"\n🔄 Los mejores {len(survivors)} individuos pasan a la siguiente generación")
            print(f"🏆 Mejor superviviente: {Colors.OKGREEN}{scored[0][0]}{Colors.ENDC} (fitness={scored[0][1]})")
            wait_and_clear("Presiona Enter para ver un ejemplo de reproducción...")
        else:
            # Modo rápido - selección sin mostrar detalles
            survivors = [ind for ind, score in scored[:POPULATION_SIZE // 2]]

        # === REPRODUCCIÓN ===
        if show_detailed:
            print_separator("FASE DE REPRODUCCIÓN", "🧬", 60)
            print(f"\n🔄 Generando {POPULATION_SIZE} nuevos individuos mediante:")
            print(f"  1️⃣ Crossover (cruzamiento)")
            print(f"  2️⃣ Mutación")
            print(f"\n📝 Se mostrarán ejemplos detallados de los primeros 2 casos...")
            wait_and_clear("Presiona Enter para comenzar con el CROSSOVER...")
        elif show_example:
            print_separator("FASE DE REPRODUCCIÓN", "🧬", 60)
            print(f"\n🔄 Generando {POPULATION_SIZE} nuevos individuos...")
            print(f"📝 Se mostrará 1 ejemplo de crossover y mutación")
            wait_and_clear("Presiona Enter para ver el ejemplo...")
        
        new_population = []
        reproduction_examples = 0
        
        while len(new_population) < POPULATION_SIZE:
            parent1, parent2 = random.sample(survivors, 2)
            
            # Determinar si mostrar detalles del proceso
            show_process_details = False
            if show_detailed and reproduction_examples < 2:
                show_process_details = True
            elif show_example and reproduction_examples < 1:
                show_process_details = True
            
            if show_process_details:
                # === CROSSOVER ===
                print_separator("CROSSOVER (CRUZAMIENTO)", "✂️", 60)
                if show_detailed:
                    print(f"\n{Colors.BOLD}Ejemplo de crossover #{reproduction_examples + 1}:{Colors.ENDC}")
                else:
                    print(f"\n{Colors.BOLD}Ejemplo de crossover (Generación {generation}):{Colors.ENDC}")
            
            # Crossover
            child = crossover(parent1, parent2, show_process=show_process_details)
            
            if show_process_details:
                wait_and_clear("Presiona Enter para continuar con la MUTACIÓN...")
                
                # === MUTACIÓN ===
                print_separator("MUTACIÓN", "⚡", 60)
                print(f"\n{Colors.BOLD}Ejemplo de mutación #{reproduction_examples + 1}:{Colors.ENDC}")
                print(f"Aplicando mutación al hijo del crossover:")
                print(f"Hijo pre-mutación: {Colors.BOLD}{child}{Colors.ENDC}")
            
            # Mutación
            child = mutate(child, show_process=show_process_details)
            
            if show_process_details:
                print(f"\n{Colors.BOLD}🎯 RESULTADO FINAL:{Colors.ENDC}")
                print(f"  Hijo final: {Colors.OKGREEN}{child}{Colors.ENDC}")
                fitness_child = visualize_fitness(child, show_details=True)
                reproduction_examples += 1
                wait_and_clear("Presiona Enter para continuar con el siguiente ejemplo...")
                
            new_population.append(child)

        if show_detailed:
            if reproduction_examples > 0:
                print_separator("REPRODUCCIÓN COMPLETADA", "✅", 60)
                print(f"\n✅ Se generaron {POPULATION_SIZE} nuevos individuos:")
                print(f"  📊 {reproduction_examples} ejemplos detallados mostrados")
                print(f"  🔄 {POPULATION_SIZE - reproduction_examples} individuos más generados")
            else:
                print_separator("REPRODUCCIÓN COMPLETADA", "✅", 60)
                print(f"\n✅ Se generaron {POPULATION_SIZE} nuevos individuos mediante crossover y mutación")
            
            wait_and_clear("Presiona Enter para ver los resultados de esta generación...")
        
        population = new_population
        
        # Pausa entre generaciones para poder seguir el proceso (solo en modo detallado)
        if show_detailed:
            print_separator("RESUMEN DE GENERACIÓN COMPLETADA", "📊", 60)
            print(f"\n✅ Generación {generation} completada")
            print(f"🏆 Mejor fitness: {best_score}/{len(TARGET)}")
            print(f"👥 Nueva población generada: {POPULATION_SIZE} individuos")
            wait_and_clear("Presiona Enter para continuar a la siguiente generación...")

# Ejecutamos
if __name__ == "__main__":
    configurar_parametros()
    genetic_algorithm()
