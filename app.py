from flask import Flask,request,jsonify

from retrieval import ( load_documents, create_embeddings, create_faiss_index, retrieve_chunks, generate_answer)

# Create Flask application
app = Flask(__name__)


# Initialize RAG pipeline
chunks = load_documents()

if not chunks:
    raise RuntimeError("No valid documentation chunks found.")

embedding_array = create_embeddings(chunks)

if embedding_array is None:
    raise RuntimeError("Failed to generate document embeddings.")

index = create_faiss_index(embedding_array)

if index is None:
    raise RuntimeError("Failed to create FAISS index.")


@app.route("/")
def home():
    return "Developer Documentation Copilot API is running!"


# Question endpoint
@app.route("/ask", methods=["POST"])
def ask_question():

    data = request.get_json(silent=True)

    if data is None:
        return jsonify({
            "error": "Please send valid JSON data."
        }), 400

    user_query = data.get("question")

    if not user_query or not user_query.strip():
        return jsonify({
            "error": "Question cannot be empty."
        }), 400
    try:
        # Retrieve relevant document chunks
        relevant_chunks = retrieve_chunks(user_query, index, chunks)

        # Check whether retrieval failed
        if relevant_chunks is None:
            return jsonify({
                "error": "Failed to retrieve relevant documentation."
            }), 500

        # Generate answer using LLM
        answer = generate_answer(user_query, relevant_chunks)

        # Check whether answer generation failed
        if answer is None:
            return jsonify({
                "error": "Failed to generate an answer."
            }), 500

    except Exception as e:
        print("RAG Error:", e)

        return jsonify({
            "error": "An error occurred while processing your question."
        }), 500

    # Extract source references
    sources = [
       {
        "document": chunk["source"],
        "section": chunk["heading"]
       }
        for chunk in relevant_chunks
    ]

    # Return response
    return jsonify({
       "question": user_query,
       "answer": answer,
       "sources": sources
    }), 200


# Run the Flask application
if __name__ == "__main__":
   app.run(debug=True, use_reloader=False)