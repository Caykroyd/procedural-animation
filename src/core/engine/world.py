class World:
    def __init__(self, game=None):
        self.game = game
        self.objs = []
        self._pending_add = []
        self._pending_remove = []
        self._locked = False

    def register(self, obj):
        if obj in self.objs or obj in self._pending_add:
            return
        if self._locked:
            self._pending_add.append(obj)
            return
        self.objs.append(obj)
        obj.world = self
        obj.create()
        return obj

    def unregister(self, obj):
        if obj in self._pending_remove:
            return
        if self._locked:
            self._pending_remove.append(obj)
            return
        if obj in self.objs:
            self.objs.remove(obj)
            obj.destroyed = True
            obj.destroy()
            obj.world = None

    def _flush_pending(self):
        if self._pending_remove:
            pending_remove = self._pending_remove
            self._pending_remove = []
            for obj in pending_remove:
                self.unregister(obj)
        if self._pending_add:
            pending_add = self._pending_add
            self._pending_add = []
            for obj in pending_add:
                self.register(obj)

    def _colliders(self):
        return [obj.collider for obj in self.objs if hasattr(obj, "collider")]

    def update(self, dt):
        self._flush_pending()
        self._locked = True
        try:
            for obj in self.objs:
                obj.update(dt)
        finally:
            self._locked = False
        self._flush_pending()

    def physics(self):
        cols = self._colliders()

        for col in cols:
            col.flip_buffer()

        self._locked = True
        try:
            n = len(cols)
            for i in range(n):
                for j in range(i):
                    col1 = cols[i]
                    col2 = cols[j]
                    if col1.overlaps(col2):
                        col1.add(col2)
                        col2.add(col1)
        finally:
            self._locked = False
        self._flush_pending()

    def draw(self, camera):
        objs = sorted(self.objs, key=lambda obj: obj.layer)
        for obj in objs:
            obj.draw(camera)
