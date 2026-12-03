from database import get_db_connection


def service_criar_material(dados, usuario_id):
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute("""
            INSERT INTO kits (
                nome,
                descricao,
                tipo
            )
            VALUES (%s, %s, %s)
            RETURNING id
        """, (
            dados["nome"],
            dados["descricao"],
            dados["tipo"],
        ))

        resultado = cur.fetchone()
        material_id = resultado["id"]

        conn.commit()
        return material_id

    finally:
        cur.close()
        conn.close()


def service_obter_materiais():
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute("""
            SELECT
                r.id,
                r.nome,
                r.descricao,
                r.tipo,
                r.ativo
            FROM kits r
            ORDER BY r.id DESC
        """)

        resultados = cur.fetchall()

        materiais = [
            {
                "id": material["id"],
                "nome": material["nome"],
                "descricao": material["descricao"],
                "tipo": material["tipo"],
                "ativo": material["ativo"]
            }
            for material in resultados
        ]

        return materiais

    finally:
        cur.close()
        conn.close()


def service_editar_material(material_id, dados):
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute("""
            UPDATE kits
            SET
                nome = %s,
                descricao = %s,
                tipo = %s,
                ativo = %s
            WHERE id = %s
        """, (
            dados["nome"],
            dados["descricao"],
            dados["tipo"],
            dados["ativo"],
            material_id
        ))

        if cur.rowcount == 0:
            return False

        conn.commit()
        return True

    finally:
        cur.close()
        conn.close()


def service_excluir_material(material_id):
    conn = get_db_connection()
    cur = conn.cursor()

    try:
        cur.execute("""
            DELETE FROM kits
            WHERE id = %s
        """, (material_id,))

        if cur.rowcount == 0:
            return False

        conn.commit()
        return True

    finally:
        cur.close()
        conn.close()