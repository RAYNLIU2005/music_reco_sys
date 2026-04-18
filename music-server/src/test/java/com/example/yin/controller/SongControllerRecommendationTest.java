package com.example.yin.controller;

import com.example.yin.domain.Song;
import com.example.yin.service.RecommendationFacade;
import com.example.yin.service.impl.SongServiceImpl;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.test.util.ReflectionTestUtils;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.setup.MockMvcBuilders;

import java.util.Collections;

import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

public class SongControllerRecommendationTest {

    private MockMvc mockMvc;
    private RecommendationFacade recommendationFacade;

    @BeforeEach
    public void setUp() {
        SongController controller = new SongController();
        recommendationFacade = mock(RecommendationFacade.class);
        ReflectionTestUtils.setField(controller, "songService", mock(SongServiceImpl.class));
        ReflectionTestUtils.setField(controller, "recommendationFacade", recommendationFacade);
        mockMvc = MockMvcBuilders.standaloneSetup(controller).build();
    }

    @Test
    public void recommendSongShouldReturnFacadeResult() throws Exception {
        Song song = new Song();
        song.setId(6);
        song.setName("兰亭序");

        when(recommendationFacade.recommendSongs(5, "rock", 1)).thenReturn(Collections.singletonList(song));

        mockMvc.perform(get("/recommend/song")
                        .param("userId", "5")
                        .param("style", "rock")
                        .param("size", "1"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.code").value(200))
                .andExpect(jsonPath("$.data[0].id").value(6))
                .andExpect(jsonPath("$.data[0].name").value("兰亭序"));
    }
}
