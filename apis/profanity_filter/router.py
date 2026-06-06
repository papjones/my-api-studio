from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field
from better_profanity import profanity

# Initialize and load default English censor words
profanity.load_censor_words()

router = APIRouter()

class ProfanityCheckRequest(BaseModel):
    text: str = Field(..., min_length=1, description="The input text to analyze and filter.")
    censor_char: str = Field("*", min_length=1, max_length=1, description="The character to use for censoring profanity. Must be exactly 1 character.")

class ProfanityCheckResponse(BaseModel):
    original_text: str = Field(..., description="The original input text.")
    censored_text: str = Field(..., description="The text with profanity replaced by the censor character.")
    contains_profanity: bool = Field(..., description="True if any profanity was detected, False otherwise.")

@router.post(
    "/",
    response_model=ProfanityCheckResponse,
    summary="Censor Profanity",
    description="Analyzes the input text, detects profanity, and returns the censored version along with a flag indicating if profanity was found."
)
async def censor_profanity(request: ProfanityCheckRequest):
    try:
        # Check if the text contains profanity
        has_profanity = profanity.contains_profanity(request.text)
        
        # Censor the text using better-profanity
        censored = profanity.censor(request.text, censor_char=request.censor_char)
        
        return ProfanityCheckResponse(
            original_text=request.text,
            censored_text=censored,
            contains_profanity=has_profanity
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"An error occurred while filtering profanity: {str(e)}"
        )

@router.get(
    "/check",
    summary="Check for Profanity",
    description="Check if the provided query parameter text contains any profanity (returns a boolean)."
)
async def check_profanity(
    text: str = Query(..., min_length=1, description="The text to check for profanity.")
):
    try:
        has_profanity = profanity.contains_profanity(text)
        return {
            "text": text,
            "contains_profanity": has_profanity
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"An error occurred while checking profanity: {str(e)}"
        )
