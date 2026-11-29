import os
import logging

from datetime import timedelta

from databricks.sdk import WorkspaceClient

logger = logging.getLogger(__name__)


class GenieClient:

    def __init__(self):
        self.space_id = os.environ["GENIE_SPACE_ID"]
        self.client = WorkspaceClient()

    def ask(self, question, conversation_id=None):

        if conversation_id:
            response = self.client.genie.create_message_and_wait(
                space_id=self.space_id,
                conversation_id=conversation_id,
                content=question,
                timeout=timedelta(minutes=3),
            )
        else:
            response = self.client.genie.start_conversation_and_wait(
                space_id=self.space_id,
                content=question,
                timeout=timedelta(minutes=3),
            )

        if response.status.value != "COMPLETED":
            raise RuntimeError(
                f"Genie response status: {response.status.value}"
            )

        result = {
            "conversation_id": response.conversation_id,
            "texts": [],
            "queries": [],
            "tables": [],
            "warnings": [],
        }

        for attachment in response.attachments or []:

            if attachment.text:
                if attachment.text.content:
                    result["texts"].append(
                        attachment.text.content
                    )

            if attachment.query:

                if attachment.query.query:
                    result["queries"].append(
                        attachment.query.query
                    )

                try:
                    query_result = (
                        self.client.genie
                        .get_message_attachment_query_result(
                            space_id=self.space_id,
                            conversation_id=response.conversation_id,
                            message_id=response.message_id,
                            attachment_id=attachment.attachment_id,
                        )
                    )

                    statement = query_result.statement_response

                    if (
                        statement
                        and statement.manifest
                        and statement.manifest.schema
                        and statement.result
                    ):
                        columns = [
                            column.name
                            for column in statement.manifest.schema.columns
                        ]

                        rows = statement.result.data_array or []

                        result["tables"].append({
                            "columns": columns,
                            "rows": rows,
                        })

                        if statement.manifest.truncated:
                            result["warnings"].append(
                                "The query result is truncated."
                            )

                        if statement.result.next_chunk_index is not None:
                            result["warnings"].append(
                                "Only the first result chunk is displayed."
                            )

                except Exception:
                    logger.exception(
                        "Unable to retrieve Genie query results"
                    )
                    result["warnings"].append(
                        "The generated SQL is available, "
                        "but its result table could not be retrieved."
                    )

        return result
