from ursina import *

class VoxelWorld(Entity):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.chunks = {}  # (cx, cz) -> Entity

    def generate_chunk(self, chunk_x, chunk_z, generator, chunk_size=16):
        """Generate one chunk as a single mesh."""
        start_x = chunk_x * chunk_size
        start_z = chunk_z * chunk_size

        vertices = []
        colors = []
        triangles = []

        # Simple cube template with UVs
        faces = [
            # front
            ([Vec3(0,0,0), Vec3(1,0,0), Vec3(1,1,0), Vec3(0,1,0)], [Vec2(0,0), Vec2(1,0), Vec2(1,1), Vec2(0,1)]),
            # right
            ([Vec3(1,0,0), Vec3(1,0,1), Vec3(1,1,1), Vec3(1,1,0)], [Vec2(0,0), Vec2(1,0), Vec2(1,1), Vec2(0,1)]),
            # back
            ([Vec3(1,0,1), Vec3(0,0,1), Vec3(0,1,1), Vec3(1,1,1)], [Vec2(0,0), Vec2(1,0), Vec2(1,1), Vec2(0,1)]),
            # left
            ([Vec3(0,0,1), Vec3(0,0,0), Vec3(0,1,0), Vec3(0,1,1)], [Vec2(0,0), Vec2(1,0), Vec2(1,1), Vec2(0,1)]),
            # top
            ([Vec3(0,1,0), Vec3(1,1,0), Vec3(1,1,1), Vec3(0,1,1)], [Vec2(0,0), Vec2(1,0), Vec2(1,1), Vec2(0,1)]),
            # bottom
            ([Vec3(0,0,1), Vec3(1,0,1), Vec3(1,0,0), Vec3(0,0,0)], [Vec2(0,0), Vec2(1,0), Vec2(1,1), Vec2(0,1)]),
        ]

        vertices = []
        uvs = []
        colors = []
        triangles = []

        for lx in range(chunk_size):
            for lz in range(chunk_size):
                wx = start_x + lx
                wz = start_z + lz
                height = generator.get_height(wx, wz)

                h = (height - (generator.base_height - 10)) / 20
                h = max(0.0, min(1.0, h))
                col = color.Color(0.15 + 0.6 * h, 0.15 + 0.6 * h, 0.2 + 0.55 * h, 1.0)

                for face_verts, face_uvs in faces:
                    base_index = len(vertices)
                    for v in face_verts:
                        vertices.append(Vec3(wx, height, wz) + v)
                        colors.append(col)
                    for uv in face_uvs:
                        uvs.append(uv)
                    triangles.extend([base_index, base_index+1, base_index+2, base_index, base_index+2, base_index+3])

        mesh = Mesh(vertices=vertices, triangles=triangles, uvs=uvs, colors=colors, mode='triangle')
        chunk_entity = Entity(
            model=mesh,
            #collider='mesh',
            texture='white_cube'
        )
        self.chunks[(chunk_x, chunk_z)] = chunk_entity
        return chunk_entity

    # Place/destroy are temporarily disabled while we use meshes.
    # We will re-add them by regenerating the affected chunk later.
    def place_voxel(self, position, color=color.white):
        return None

    def destroy_voxel(self, position):
        return False