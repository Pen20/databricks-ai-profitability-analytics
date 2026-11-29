import os
import logging

import pandas as pd
import streamlit as st

from genie_client import GenieClient
from databricks.sdk.core import Config

logger = logging.getLogger(__name__)


def render_response(response):

    for text in response.get("texts", []):
        st.markdown(text)

    for table in response.get("tables", []):

        df = pd.DataFrame(
            table["rows"],
            columns=table["columns"],
        )

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True,
        )

    for warning in response.get("warnings", []):
        st.warning(warning)

    if response.get("queries"):

        with st.expander("View generated SQL"):

            for query in response["queries"]:
                st.code(query, language="sql")

    if not any(
        response.get(key)
        for key in ["texts", "tables", "queries"]
    ):
        st.info("No answer was returned by Genie.")


def render_chat():

    st.subheader("AI Profitability Assistant")

    st.caption(
        "Conversational financial analytics powered "
        "by Databricks Genie."
    )

    if not os.getenv("GENIE_SPACE_ID"):
        st.warning("The Genie resource is not configured.")
        return

    if "genie_conversation_id" not in st.session_state:
        st.session_state.genie_conversation_id = None

    if "genie_messages" not in st.session_state:
        st.session_state.genie_messages = []

    if st.button("New conversation"):
        st.session_state.genie_conversation_id = None
        st.session_state.genie_messages = []
        st.rerun()

    st.markdown(
        """
        Ask questions about revenue, profit, products,
        countries, customer segments, discounts and
        monthly financial performance.
        """
    )

    st.caption(
        "The assistant analyzes the full financial dataset. "
        "Dashboard filters are not automatically applied."
    )

    st.link_button(
        "Open Databricks Genie",
        f"{Config().host.rstrip(chr(47))}/genie/rooms/"
        f"{os.environ['GENIE_SPACE_ID']}"
    )

    if not st.session_state.genie_messages:

        with st.expander("Example questions", expanded=True):

            st.markdown(
                """
                - What is the overall profit margin?
                - Rank products by total profit.
                - Which country generates the highest profit?
                - How do discounts affect profitability?
                - Compare monthly revenue and profit growth.
                """
            )

    for message in st.session_state.genie_messages:

        with st.chat_message(
            message["role"],
            avatar=":material/person:" if message["role"] == "user" else ":material/smart_toy:",
        ):

            if message["role"] == "user":
                st.markdown(message["content"])
            else:
                render_response(message["content"])

    question = st.chat_input(
        "Ask a question about financial performance..."
    )

    if question:

        st.session_state.genie_messages.append({
            "role": "user",
            "content": question,
        })

        with st.chat_message("user", avatar=":material/person:"):
            st.markdown(question)

        with st.chat_message("assistant", avatar=":material/smart_toy:"):

            try:
                with st.spinner("Analyzing financial data..."):

                    client = GenieClient()

                    response = client.ask(
                        question=question,
                        conversation_id=(
                            st.session_state.genie_conversation_id
                        ),
                    )

                st.session_state.genie_conversation_id = (
                    response["conversation_id"]
                )

                st.session_state.genie_messages.append({
                    "role": "assistant",
                    "content": response,
                })

                render_response(response)

            except Exception:
                logger.exception("Genie request failed")

                st.error(
                    "The AI assistant could not complete "
                    "your request. Check the application logs "
                    "or open Databricks Genie directly."
                )

    st.divider()

    st.caption(
        "AI-generated financial insights should be "
        "validated against trusted SQL results."
    )
