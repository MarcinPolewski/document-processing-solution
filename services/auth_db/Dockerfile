FROM postgres:16

# Copy the initialization script
COPY entrypoint.sql /docker-entrypoint-initdb.d/

# Set proper permissions
RUN chmod 644 /docker-entrypoint-initdb.d/entrypoint.sql