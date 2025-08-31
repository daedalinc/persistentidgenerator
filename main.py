# This is the main program to test persistent ID generation
from persistentidgenerator import seqguidgen as idgen


# Create the ID generator instance
id_generator = idgen.guidgen()

# Generate a random ID and extract the components
generated_id = id_generator.generate_id("oth")
id_components = [generated_id.masterId, generated_id.numericId, generated_id.category]

# Display the ID components
print(id_components)

# Check log output and errors
print("--checking log output and errors--")
print(id_generator.logout)
print(id_generator.logerr)
