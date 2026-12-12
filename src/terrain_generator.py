import random
from perlin_noise import PerlinNoise

class TerrainGenerator:
    def __init__(self, seed=None, base_height=32):
        self.seed = seed if seed is not None else random.randint(0, 1_000_000)
        self.base_height = base_height
        self.noise = PerlinNoise(octaves=3, seed=self.seed)
        self.craters = self._generate_craters()

    def _generate_craters(self):
        """Pre-generate a small set of craters that can overlap."""
        craters = []
        
        # A few big craters (15-20 deep)
        for _ in range(3):
            craters.append({
                'x': random.randint(-40, 40),
                'z': random.randint(-40, 40),
                'radius': random.randint(8, 14),
                'depth': random.randint(15, 20)
            })
            
        # More small craters (2-3 deep)
        for _ in range(12):
            craters.append({
                'x': random.randint(-50, 50),
                'z': random.randint(-50, 50),
                'radius': random.randint(2, 4),
                'depth': random.randint(2, 3)
            })
            
        return craters

    def get_height(self, x, z):
        # Rolling hills around base_height
        n = self.noise([x * 0.04, z * 0.04])
        height = self.base_height + int(n * 3)  # ±3 blocks of hills

        # Apply overlapping craters
        for crater in self.craters:
            dx = x - crater['x']
            dz = z - crater['z']
            dist = (dx*dx + dz*dz) ** 0.5
            if dist < crater['radius']:
                # Smooth falloff toward the edge
                falloff = 1 - (dist / crater['radius'])
                height -= int(crater['depth'] * falloff)

        return max(height, 1)  # never go below 1