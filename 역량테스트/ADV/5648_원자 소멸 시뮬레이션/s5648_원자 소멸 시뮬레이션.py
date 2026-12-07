# SWEA 26945 - 새로운 버스 노선

T = int(input())

for test_case in range(1,T+1) :
    n = int(input())
    atoms = []
    delta = [(-1,0),(1,0),(0,-1),(0,1)]
    energy = 0

    for _ in range(n):
        a,b,c,d = map(int, input().split())
        atom = [(a,b),c,d]
        atoms.append(atom)

    while atoms :
        # 0.5s
        for atom in atoms:
            i,j = atom[0]
            di,dj = delta[atom[1]]

            atom[0] = (i + di, j + dj)

        for i in range(len(atoms)):
            for j in range(i+1,len(atoms)):
                if atoms[i][0] == atoms[j][0]:
                    energy += (atoms[i][2] + atoms[j][2])
                    atoms[i][2] = 0
                    atoms[j][2] = 0

        atoms = [atom for atom in atoms if atom[2] != 0]

    print(f"#{test_case} {energy}")