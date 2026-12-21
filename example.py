def public_item(row):
    if type(row.get("id")) is not int or type(row.get("label")) is not str:
        return None
    return {"id": row["id"], "label": row["label"]}


if __name__ == "__main__":
    assert public_item({"id":1,"label":"A","internal":True}) == {"id":1,"label":"A"}
    assert public_item({"id":True,"label":"A"}) is None
    assert public_item({}) is None
    print("All examples passed")
