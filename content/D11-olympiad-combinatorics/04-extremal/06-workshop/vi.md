---
title: Xưởng thực hành dưới cột buồm
form: 2
quote: "Xin trả lại mọi thứ đang ướt, và mọi thứ vốn dĩ là của bạn."
by: "Giấy dán trên cửa gian phòng cột buồm"
---

Chiếc bàn tròn đã được đẩy sát vào tường, mấy chiếc võng đang có người nằm, nên xin bạn làm khe khẽ. Trên bàn là những thứ chương này để lại: đồng xu thay cho người, que diêm thay cho cú ném, phấn, và một cuộn dây có một nút thắt. Thí nghiệm nào cũng hỏi trước rồi mới trả lời. Bạn hãy nói to điều mình đoán rồi hẵng bắt tay vào làm. Kết quả của chúng tôi nằm sau phần câu đố.

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: một đồng xu lĩnh được mấy cú ném?

Bạn cần bảy đồng xu cùng loại, vài que diêm, một tờ giấy và một dải giấy để đo. Mỗi đồng xu là một người, và người nào cũng ném vào người gần mình nhất, như trong truyện 4.3. Khoảng cách đo từ tâm đến tâm, và không có hai khoảng cách nào bằng nhau. Từ mỗi đồng xu, hãy đặt một que diêm chỉ về đồng xu gần nó nhất.

Với một số lẻ đồng xu thì luôn có người còn khô. Bây giờ ta hỏi ngược lại. Một đồng xu nằm giữa tờ giấy, và nó phải lĩnh càng nhiều cú ném càng tốt. Hai hay ba que diêm thì dễ. Bạn làm được nhiều nhất mấy que? Hãy thử với năm đồng xu xung quanh trước khi lấy thêm đồng xu thứ bảy.

![Hình 1. Ba đồng xu đã ném vào đồng xu ở giữa. Liệu có còn chỗ cho đồng thứ tư, thứ năm, thứ sáu?](figs/01-vi.svg)

Nếu không được, hãy tìm hai đồng xu vòng ngoài mà nhìn từ giữa ra thì sát nhau nhất. Trong hai đồng ấy, đồng nằm xa hơn sẽ ném vào đâu?

### Thí nghiệm thứ hai: cố ý đi vào chỗ tắc

Dùng bút chì chép lại mạng ở Hình 2. Mạng có mười điểm, và mỗi điểm là chỗ gặp nhau của ba đường nối. Nói như truyện 4.2, mạng là một đồ thị, điểm là đỉnh, đường nối là cạnh. Đặt một đồng xu nhỏ lên một điểm rồi đẩy nó đi theo các đường nối. Rời điểm nào thì gạch điểm ấy, vì không được quay lại. Sớm muộn đồng xu cũng tắc, khi mọi đường nối đều dẫn về những điểm đã qua.

![Hình 2. Mười điểm và mười lăm đường nối. Mỗi điểm có ba đường nối, và không đường nối nào cắt đường nối nào.](figs/02-vi.svg)

Hai người có thể cùng chơi với hai bản chép. Một người muốn tắc thật sớm, người kia muốn tắc thật muộn. Người thứ nhất tắc sau mấy điểm, còn người thứ hai đi được đến mấy điểm? Điểm xuất phát cũng tính. Sau đó hãy nhìn điểm cuối cùng. Ở đó có ba đường nối. Đường nối nào dẫn ngược về xa nhất trên lối bạn đã đi? Đường nối ấy khép lại một chu trình. Hãy đi một vòng theo nó. Chu trình này nhỏ nhất là mấy điểm? Trong mạng có những chu trình chỉ gồm ba điểm, chẳng hạn K, L, P. Có khi nào bạn gặp một chu trình như thế không?

### Thí nghiệm thứ ba: tám cái móc

Trên bức tường này có bốn móc đỏ và bốn móc xanh, không có ba móc nào thẳng hàng. Mỗi móc đỏ nối với một móc xanh, như trong truyện 4.5. Lúc đầu $1$ nối với C, $2$ với D, $3$ với B và $4$ với A. Có một cặp dây cắt nhau. Tất cả có $4\cdot3\cdot2\cdot1=24$ cách, và một trong số đó tốn ít dây hơn mọi cách còn lại.

::: {.play #eight-hooks}
![](figs/03-vi.svg)

**Hãy tìm cách nối tốn ít dây nhất.** Mỗi lần, hai móc đỏ đổi móc xanh cho nhau, và bạn đổi bao nhiêu lần cũng được. Trước mỗi lần đổi hãy đoán hai điều: dây có ngắn đi không, và số chỗ cắt nhau có giảm không?

Trên giấy thì làm như sau. Chép tám cái móc lên giấy kẻ ô, vẽ bốn sợi dây bằng bút chì, và lấy độ dài trong bảng phía dưới. Mỗi lần đổi thì tẩy hai đường và vẽ hai đường mới.
:::

Đây là độ dài của cả mười sáu sợi dây có thể có, tính bằng bước và làm tròn đến phần mười. Bạn hãy cộng các số đã làm tròn. Chương trình trên trang web của xưởng cũng làm như thế, nên hai bên ra cùng một tổng. Lúc đầu tổng là $12{,}0+5{,}1+7{,}6+6{,}1=30{,}8$.

| Từ móc | đến A | đến B | đến C | đến D |
|---|---:|---:|---:|---:|
| 1 | 10,3 | 4,1 | 12,0 | 5,1 |
| 2 | 9,5 | 2,2 | 12,2 | 5,1 |
| 3 | 4,1 | 7,6 | 4,1 | 3,0 |
| 4 | 6,1 | 10,3 | 2,2 | 5,4 |

Khi đã có một cách không còn chỗ cắt, bạn hãy tự hỏi đó có nhất thiết là cách ngắn nhất không.

## Câu đố

Trong mỗi câu đố, bạn phải tự chọn xem nên hỏi ai. Riêng câu đầu thì Oliver đã chọn sẵn. Cậu chọn thế có được không?

1. Oliver chứng minh rằng $1$ là số nguyên lớn nhất. "Lấy số nguyên lớn nhất $n$. Khi đó $n\cdot n$ cũng là số nguyên, nên nó không lớn hơn $n$. Nhưng từ $1$ trở lên thì $n\cdot n$ lớn hơn $n$, trừ khi $n=1$. Vậy số lớn nhất là $1$." Sai ở chỗ nào?
2. Mười hai người có chiều cao khác nhau đứng thành $3$ hàng, mỗi hàng $4$ người. Ở mỗi hàng ngang ta tìm người cao nhất, và người thấp nhất trong ba người ấy được đội mũ đỏ. Ở mỗi cột dọc ta tìm người thấp nhất, và người cao nhất trong bốn người ấy được đội mũ xanh. Người đội mũ xanh có thể cao hơn người đội mũ đỏ không?
3. Mười hai số được viết quanh một chiếc bàn. Số nào cũng lớn hơn hoặc bằng trung bình cộng của hai số bên cạnh. Chứng tỏ rằng cả mười hai số bằng nhau.
4. Một mạng có hữu hạn điểm, có ít nhất một đường nối và không có chu trình nào. Chứng tỏ rằng có ít nhất hai điểm chỉ có đúng một đường nối.
5. Trên tờ giấy có hữu hạn điểm, không phải tất cả cùng nằm trên một đường thẳng. Chứng tỏ rằng có ba điểm là đỉnh của một tam giác không chứa điểm nào khác, cả ở bên trong lẫn trên cạnh.
6. Trên tường có bảy cái chốt, không có ba chốt nào thẳng hàng. Một sợi dây khép kín phải đi qua mỗi chốt đúng một lần rồi trở về chốt đầu, gồm những đoạn thẳng không cắt nhau. Chứng tỏ rằng việc này làm được.
7. Những số nguyên nào từ $0$ trở lên thỏa mãn $x^2+y^2=3z^2$? Hãy dùng điều sau: một số chính phương chia cho $3$ chỉ có thể dư $0$ hoặc $1$.
8. Trong một mạng có hữu hạn điểm, mỗi điểm có ít nhất ba đường nối. Chứng tỏ rằng có một chu trình gồm một số chẵn điểm.

::: {.answers}
**Lời giải.** *Thí nghiệm thứ nhất.* Năm cú ném thì được, chẳng hạn đặt năm đồng xu cách giữa $5{,}0$; $5{,}2$; $5{,}4$; $5{,}6$ và $5{,}8$ xentimét, với các góc bằng nhau, mỗi góc $72$ độ. Khi đó hai đồng xu cạnh nhau ở vòng ngoài cách nhau hơn $5{,}9$ xentimét. Sáu cú ném thì không được. Sáu đồng xu tạo thành sáu góc quanh điểm giữa với tổng $360$ độ, nên góc nhỏ nhất không quá $60$ độ. Xét tam giác gồm điểm giữa và hai đồng xu của góc ấy. Ba góc của tam giác có tổng $180$ độ, mà góc tại đồng xu giữa không quá $60$ độ, nên một trong hai góc kia ít nhất là $60$ độ. Trong tam giác, cạnh dài nhất nằm đối diện góc lớn nhất. Vậy cạnh nối hai đồng xu vòng ngoài không vượt quá cạnh lớn nhất trong hai cạnh kia. Mà không có khoảng cách nào bằng nhau, nên nó ngắn hơn hẳn. Thế là trong hai đồng vòng ngoài, đồng xa giữa hơn sẽ ném vào đồng kia chứ không ném vào đồng xu giữa.

*Thí nghiệm thứ hai.* Có thể tắc ngay sau bốn điểm, chẳng hạn với N, L, P, K. Cũng có thể đi hết cả mười điểm. Chu trình do điểm cuối khép lại không bao giờ có ít hơn bốn điểm. Từ điểm cuối có ba đường nối khác nhau dẫn ngược về, nên đường nối xa nhất lùi ít nhất ba bước. Chu trình K, L, P vẫn ở đó, nhưng với cách tìm này thì ta không gặp nó.

| Đường đi cho đến khi tắc | Số điểm | Chu trình của đường nối lùi xa nhất |
|---|---:|---|
| N, L, P, K | 4 | N, L, P, K |
| K, N, T, M, O, R, Q | 7 | T, M, O, R, Q |
| K, L, N, T, M, Q, R, O, S, P | 10 | cả mười điểm |

*Thí nghiệm thứ ba.* Nếu gỡ chỗ cắt nhau của $1$ và $4$ thì dây ngắn đi, nhưng lại có nhiều chỗ cắt hơn trước. Từ đó trở đi, sửa kiểu gì cũng dẫn đến cách ngắn nhất. Cách ấy tốn $13{,}6$ bước dây: $1$ nối với D, $2$ với B, $3$ với A và $4$ với C.

| Móc 1, 2, 3, 4 nối với | Tổng độ dài, tính bằng bước | Số chỗ cắt |
|---|---:|---:|
| C, D, B, A | 30,8 | 1 |
| A, D, B, C | 25,2 | 2 |
| B, D, A, C | 15,5 | 1 |
| D, B, A, C | 13,6 | 0 |

Còn hai cách nữa cũng không có chỗ cắt: A, B, D, C tốn $17{,}7$ bước và A, B, C, D tốn $22{,}0$ bước. Vậy một cách không có chỗ cắt chưa chắc đã là cách ngắn nhất. Chiếc máy tính của chúng tôi đã cộng đủ cả $24$ cách, nên chúng tôi biết $13{,}6$ là nhỏ nhất.

*Câu đố.*

1. Không có số nguyên lớn nhất. Phép chứng minh này chỉ cho biết rằng nếu có thì số ấy phải là $1$. Bước đầu tiên của phương pháp, nói vì sao có cái lớn nhất, đã bị bỏ qua.
2. Không thể. Hãy nhìn người đứng ở chỗ hàng ngang của mũ đỏ gặp cột dọc của mũ xanh. Ở Hình 3, đó là người cao $154$ xentimét. Người này không cao hơn người đội mũ đỏ, vì mũ đỏ là người cao nhất hàng. Người này cũng không thấp hơn người đội mũ xanh, vì mũ xanh là người thấp nhất cột. Vậy người đội mũ xanh không bao giờ cao hơn. Có khi cả hai chiếc mũ về tay một người, và người ấy phải tự quyết định đội chiếc nào lên trên.
3. Trong mười hai số phải có một số nhỏ nhất. Gọi nó là $m$. Hai số bên cạnh đều ít nhất bằng $m$, nên trung bình cộng của chúng ít nhất bằng $m$. Nhưng trung bình cộng ấy không vượt quá $m$. Vậy cả hai số bên cạnh đều bằng $m$. Lại lý luận như thế với hai số ấy, và cứ vậy đi hết vòng bàn.
4. Chỉ có hữu hạn điểm, nên chỉ có hữu hạn đường đi không qua điểm nào hai lần. Lấy một đường đi dài nhất trong số đó. Nó có ít nhất một đường nối, nên điểm đầu khác điểm cuối. Giả sử điểm cuối có thêm một đường nối thứ hai. Đường nối này hoặc dẫn đến một điểm mới và làm đường đi dài thêm, hoặc dẫn về đường đi và khép lại một chu trình. Cả hai đều không thể. Với điểm đầu cũng vậy.
5. Chỉ có hữu hạn tam giác có đỉnh là các điểm ấy, và ít nhất một tam giác có diện tích lớn hơn $0$. Lấy một tam giác có diện tích nhỏ nhất trong số lớn hơn $0$. Giả sử có điểm khác nằm bên trong hoặc trên cạnh. Ta chọn hai đỉnh sao cho điểm ấy không nằm trên đường thẳng qua chúng. Cùng với hai đỉnh này, nó tạo thành một tam giác có diện tích nhỏ hơn mà vẫn lớn hơn $0$. Vô lý.
6. Chỉ có hữu hạn cách đi một vòng. Lấy một vòng ngắn nhất. Nếu đoạn từ $A$ đến $B$ cắt đoạn từ $C$ đến $D$, ta có thể đi từ $A$ sang $C$, rồi theo vòng cũ đi ngược từ $C$ về $B$, rồi từ $B$ sang $D$. Đó vẫn là một vòng qua mọi chốt, và nó ngắn hơn, lý do cũng giống như với hai con kiến.
7. Chỉ có $x=y=z=0$. Tổng $x^2+y^2$ chia hết cho $3$, mà mỗi số dư là $0$ hoặc $1$, nên cả hai số dư đều là $0$. Vậy $x$ và $y$ chia hết cho $3$, còn $x^2+y^2$ chia hết cho $9$. Suy ra $z^2$ chia hết cho $3$, và $z$ cũng thế. Do đó $x/3$; $y/3$; $z/3$ cũng là một nghiệm nguyên, với $z$ nhỏ hơn nếu $z$ khác $0$. Cầu thang phải dừng, nên $z=0$, và khi đó $x=y=0$.
8. Như ở câu 4, có một đường đi dài nhất không qua điểm nào hai lần. Mọi đường nối ở điểm cuối đều dẫn ngược về đường đi ấy. Một đường nối lùi $1$ bước. Lấy thêm hai đường nối nữa, chúng lùi $p$ bước và $q$ bước, với $p<q$. Đường nối lùi $p$ bước khép lại một chu trình có $p+1$ điểm, đường nối lùi $q$ bước khép lại một chu trình có $q+1$ điểm. Nếu một trong hai số ấy chẵn thì xong. Nếu cả hai đều lẻ thì $p$ và $q$ đều chẵn. Khi đó lấy hai đường nối xa, cùng với phần đường đi nằm giữa hai đầu của chúng. Ở Hình 4, đó là chu trình vẽ nét đậm. Phần đường đi ấy có $q-p$ bước, tức là $q-p+1$ điểm. Thêm điểm cuối nữa thì chu trình có $q-p+2$ điểm, và số này chẵn.

![Hình 3. Một ví dụ cho câu 2, chiều cao tính bằng xentimét. Vòng tròn đánh dấu người đứng ở hàng của mũ đỏ và cột của mũ xanh.](figs/04-vi.svg)

![Hình 4. Một ví dụ cho câu 8, với p = 2 và q = 4. Các nét đậm tạo thành một chu trình bốn điểm.](figs/05-vi.svg)
:::

## Sổ tay của cả chương

| Truyện | Ta đã hỏi ai | Vì sao có người ấy | Câu trả lời |
|---|---|---|---|
| 4.1 | Đống kẹo nhiều nhất | Có tám đống | Hai bên không thể nhiều hơn tớ, nên cũng bằng tớ |
| 4.2 | Cột cuối của một đường đi dài nhất | Có hữu hạn cột | Dây của tớ đều quay về đường đi |
| 4.3 | Hai người đứng gần nhau nhất | Có hữu hạn khoảng cách | Bọn tớ ném trúng nhau |
| 4.4 | Cặp cánh buồm có số nhỏ nhất | Số nguyên từ 0 trở lên | Dưới tớ không còn gì, và ở đây thấy được số chính phương |
| 4.5 | Cách nối tốn ít dây nhất | Có hữu hạn cách | Còn chỗ cắt thì tớ đâu phải là ngắn nhất |

Cột thứ ba là cột hay bị quên nhất. Bỏ cột ấy đi thì Oliver chứng minh được cả chuyện $1$ là số nguyên lớn nhất.

::: {.verse}
**Hỏi ai trước**

| Đừng tìm người đứng giữa hàng,
|     Hai bên có bạn, dễ dàng nép theo.
| Hỏi người đứng ở mép đèo,
|     Hết đường để bước, hết trèo lên thêm.
|
| Kẹo đâu nhiều nhất, hỏi xem,
|     Ai gần nhau nhất, ai thèm đứng xa.
| Trước khi hỏi, phải chỉ ra
|     Rằng người ấy có, kẻo mà hỏi không.
:::

## Cánh cửa tiếp theo

Lúc mọi người ra về thì trời đổ mưa, nên ai cũng đi lấy áo khoác. Phòng gửi áo của khu trò chơi có mười hai cái móc, mà tối hôm ấy người ta gửi đến mười ba chiếc áo. Vậy phải có một cái móc treo hai áo. Oliver muốn biết đó là móc nào, vì trong túi áo cậu có một chiếc bánh kẹp, và cậu không muốn chiếc bánh nằm dưới một cái áo ướt.

Cậu thử làm theo cách của chương này và hỏi cái móc treo nhiều áo nhất. Móc ấy có thật, vì chỉ có mười hai cái. Nếu nó treo không quá một áo thì tất cả các móc gộp lại có nhiều nhất mười hai áo. Vậy nó treo ít nhất hai áo. Lý luận ấy đúng, mà chẳng giúp được gì cho cậu. Cái móc nhiều áo nhất có thể là móc đầu tiên, cũng có thể là móc thứ bảy. Nếu ai đó treo áo theo kiểu khác thì có khi nó lại là một cái móc khác.

![Hình 5. Hai kiểu treo mười ba chiếc áo lên mười hai cái móc. Kiểu nào cũng có hai áo chung một móc, nhưng ở đây không phải cùng một móc.](figs/06-vi.svg)

Đống kẹo nhiều nhất, cột buồm cuối cùng, cách nối ngắn nhất: chúng đứng ở ngoài rìa, nên mới mách được ta điều gì đó. Còn cái móc nhiều áo nhất chỉ mách rằng trên nó có hai chiếc áo. Biết thế mà không ai nói được đó là móc nào, là hai chiếc áo nào, thì có ích gì không?
