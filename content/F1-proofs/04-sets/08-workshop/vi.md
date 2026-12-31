---
title: Những gì còn lại trong nhà
form: 2
quote: "Chưa bao giờ trong tôi lại có nhiều chỗ đến thế."
by: "Ngôi nhà, hôm thứ Bảy"
---

Ông khách có ba chiếc mũ đã đi từ hôm thứ Sáu, dưới nách cắp chiếc hộp dẹt màu xám. Người khuân vác còn thắt cho nó một chiếc nơ. Ba chiếc mũ nằm lại ở bậc thang cuối cùng.

Ngoài ra còn ít dây, vài chiếc tách và rất nhiều sàn nhà. Đến tối xe mới tới, mà bà Quonna chẳng còn gì để gói, nên bà đứng lên cuộn hợp đồng, mặt buồn thiu. "Thế thì ta dùng những thứ đang có," Alice nói. Ý cô là ba thí nghiệm, bảy câu đố, và một trang giấy đủ chỗ cho cả chương.

![Hình 1. Sáng thứ Bảy. Mọi thứ khác đã nằm trong hộp.](figs/01-vi.svg)

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: bốn vòng dây

Bạn cần bốn vòng dây, một cái bàn và một nắm hạt đậu. Không có dây thì úp cốc, úp chén mà vẽ vòng tròn cũng được.

Ở 4.3, ba chiếc vòng chia sàn nhà thành tám chỗ, vì mỗi món trả lời ba lần, có hoặc không. Với bốn vòng thì phải có $2\cdot2\cdot2\cdot2=16$ chỗ. Bạn hãy đặt bốn vòng thật tròn, rồi thả một hạt đậu vào mỗi chỗ tìm được. Phần sàn bên ngoài cũng tính là một chỗ. Bạn cần bao nhiêu hạt?

Oliver dùng mười bốn hạt, xê dịch một vòng, rồi dùng mười ba hạt. Lần sau lại mười bốn. Cậu tin chắc là mình chỉ kém may.

![Hình 2. Bên trái là bốn vòng tròn với 14 chỗ. Bên phải là bốn vòng dài với đủ 16 chỗ.](figs/02-vi.svg)

Chẳng phải tại vận may. Hai vòng tròn khác nhau cắt nhau ở nhiều nhất hai điểm. Vì vậy vòng thứ tư gặp ba vòng kia ở nhiều nhất sáu điểm, và các điểm ấy cắt nó thành nhiều nhất sáu khúc. Mỗi khúc chia một chỗ cũ làm hai. Tám chỗ cũ thêm sáu chỗ mới là mười bốn.

| Số vòng | Số chỗ cần có | Nhiều nhất với vòng tròn |
|---|---|---|
| $1$ | $2$ | $2$ |
| $2$ | $4$ | $2+2=4$ |
| $3$ | $8$ | $4+4=8$ |
| $4$ | $16$ | $8+6=14$ |
| $5$ | $32$ | $14+8=22$ |

Nhưng có ai bảo vòng phải tròn đâu. Bạn hãy kéo dài các vòng dây ra, như bên phải hình vẽ. Hai vòng dài có thể cắt nhau ở bốn điểm, và thế là đủ mười sáu chỗ. Lỗi ở hình vẽ, các tập hợp thì vô can. Hình có bốn vòng tròn bỏ sót hai trường hợp mà không báo cho bạn biết. Bên trái chẳng có chỗ nào cho một món nằm trong vòng 1 và vòng 3 mà không nằm trong vòng nào khác.

### Thí nghiệm thứ hai: mỗi lần một chiếc mũ

Ba chiếc mũ có tám chiếc hộp, từ $\varnothing$ đến $\{1,2,3\}$. Bạn bắt đầu với cái đầu trần. Mỗi bước đội thêm một chiếc hoặc bỏ ra một chiếc. Có thể đi qua cả tám trạng thái, mỗi trạng thái đúng một lần, rồi bước cuối cùng lại về đầu trần không? Không có mũ thì dùng ba đồng xu: mặt ngửa nghĩa là đang đội.

::: {.play #hat-walk}
![Hình 3. Tám trạng thái ở các đỉnh của một hình lập phương. Mỗi bước đi dọc một cạnh.](figs/03-vi.svg)

Trên giấy: vẽ hình lập phương, xuất phát từ $\varnothing$, đi dọc các cạnh và không đến đỉnh nào hai lần.
:::

Đây là một lời giải. Bạn hãy vừa đọc vừa lần ngón tay trên hình lập phương:

$$
\begin{gathered}
\varnothing,\ \{1\},\ \{1,2\},\ \{2\},\\
\{2,3\},\ \{1,2,3\},\ \{1,3\},\ \{3\}
\end{gathered}
$$

Từ $\{3\}$ thêm một bước là về $\varnothing$. Lời giải này có cách làm hẳn hoi. Bốn trạng thái đầu là đường đi cho hai chiếc mũ. Sau đó đội mũ ngủ lên, rồi đi lại đường ấy theo chiều ngược. Vì thế có đường đi cho ba mũ thì có đường đi cho bốn mũ, và cứ thế với mọi số mũ.

![Hình 4. Đường đi qua tám chiếc hộp. Giữa hai hộp cạnh nhau chỉ có một chiếc mũ thay đổi.](figs/04-vi.svg)

Bây giờ là câu khó hơn. Có thể bắt đầu với đầu trần, qua đủ tám trạng thái, và kết thúc với *đúng hai* chiếc mũ không? Oliver thử suốt mười lăm phút. Alice thì đếm số bước. Tám trạng thái cần bảy bước. Mỗi bước làm số mũ thay đổi một đơn vị, nên chẵn thành lẻ, lẻ thành chẵn. Lúc đầu có $0$ chiếc, là số chẵn. Sau bảy bước thì số mũ là lẻ, mà hai thì không lẻ. Không có đường đi nào như thế, dù khéo đến đâu.

### Thí nghiệm thứ ba: bản danh sách ở ngoài

Bạn lấy ba bản danh sách và tùy ý chọn xem bản nào ghi tên bản nào. Rồi lật ngược hàng chéo để được bản mới, như ở 4.7. Hãy thử chọn sao cho bản mới trùng với một trong các bản cũ. Trên màn hình, chạm vào một ô của bảng là chấm hoặc xóa dấu chấm ở ô đó.

::: {.play #own-name}
![Hình 5. Bốn bản danh sách và bản mới. Nó khác từng bản ở ô nằm trên hàng chéo.](figs/05-vi.svg)

Trên giấy: kẻ một cái bảng, mỗi bản danh sách có một hàng và một cột, rồi chấm vào những ô bạn thích. Hàng mới có chấm ở đúng những chỗ mà hàng chéo không có.
:::

Trong hình có bốn bản danh sách.

| Bản | Nó ghi tên | Có ghi tên chính mình không? | Có trên bản mới không? |
|---|---|---|---|
| A | B | không | có |
| B | A, B | có | không |
| C | A, C, D | có | không |
| D | chẳng bản nào | không | có |

Bản mới ghi tên A và D. Trong bốn bản kia không bản nào như thế. Bạn chấm cách khác cũng không thành, vì lí do đã nói ở 4.7: bản mới khác bản thứ nhất ở ô thứ nhất, khác bản thứ hai ở ô thứ hai, và cứ thế cho đến bản cuối cùng.

Có *một bản nào đó* bị thiếu thì cũng dễ đoán. Với bốn cái tên, có thể lập $2^4=16$ bản danh sách khác nhau, giống như với bốn chiếc mũ, mà trong tập hồ sơ chỉ có bốn bản. Hàng chéo làm được nhiều hơn. Nó chỉ ra hẳn một bản bị thiếu, và bạn chỉ cần xem bốn trong số mười sáu ô của bảng.

Có thể chữa bằng cách cho bản mới vào tập hồ sơ không? Được chứ. Khi ấy tập hồ sơ có năm bản, cái bảng có thêm hàng thứ năm và cột thứ năm, và lại có một bản mới không nằm trong đó. Trong trò chơi có một nút làm việc này cho bạn.

## Câu đố

1. Cho $A=\{1,\{1\},\{2\}\}$. Những câu nào đúng: $1\in A$, $\{1\}\in A$, $\{1\}\subseteq A$, $2\in A$, $\{\{2\}\}\subseteq A$, $\{2\}\subseteq A$?
2. Oliver muốn chứng minh: nếu $A\cup C=B\cup C$ thì $A=B$. Cậu viết: *(a) Lấy $x\in A$. (b) Khi đó $x\in A\cup C$. (c) Do đó $x\in B\cup C$. (d) Do đó $x\in B$.* Dòng nào sai? Hãy cho một phản ví dụ. Nếu biết thêm $A\cap C=B\cap C$ thì sao?
3. Có phải $\mathcal P(A)\cap\mathcal P(B)=\mathcal P(A\cap B)$ với mọi tập hợp không? Thay bằng dấu $\cup$ thì có còn đúng không?
4. Với $n=1,2,3,\ldots$, gọi $M_n$ là tập hợp mọi số tự nhiên là bội của $n$. Hãy tìm hợp và giao của tất cả các $M_n$.
5. Trong ba mươi người khách có mười tám người mang ô, mười lăm người đi ủng. Ít nhất có bao nhiêu người vừa mang ô vừa đi ủng? Nhiều nhất là bao nhiêu?
6. Khi nào thì $A\times B=B\times A$?
7. Một thư viện có cuốn mục lục ghi mọi cuốn sách trong thư viện không nhắc đến chính mình. Cuốn mục lục cũng là một cuốn sách. Nó có được đứng trong thư viện không? Còn cuốn mục lục ghi mọi cuốn sách trong thư viện *có* nhắc đến chính mình thì sao?

::: {.answers}
**Lời giải.** 1. Câu thứ nhất, thứ hai, thứ ba và thứ năm. Số $1$ và chiếc hộp $\{1\}$ đều nằm trong $A$, nên $\{1\}$ vừa là phần tử, vừa là tập con. Số $2$ không nằm rời trong $A$, nên câu thứ tư và câu thứ sáu sai. 2. Dòng (d). Có thể $x$ chỉ đến từ $C$. Phản ví dụ: $A=\{1\}$, $B=\varnothing$, $C=\{1\}$. Có thêm đẳng thức thứ hai thì điều đó đúng. Nếu $x\in A$ cũng thuộc $C$ thì $x\in A\cap C=B\cap C$, nên $x\in B$. Nếu $x$ không thuộc $C$ thì dòng (d) đúng. Chiều từ $B$ sang $A$ cũng làm như vậy. 3. Câu đầu đúng: một tập hợp vừa là tập con của $A$, vừa là tập con của $B$ khi và chỉ khi mỗi phần tử của nó thuộc cả hai. Với dấu $\cup$ thì không đúng cho mọi tập hợp. Khi $A=\{1\}$ và $B=\{2\}$, tập hợp $\{1,2\}$ là tập con của $A\cup B$, nhưng không phải tập con của $A$, cũng không phải tập con của $B$. 4. Hợp là $\mathbb N$, vì riêng $M_1$ đã là cả $\mathbb N$. Giao là $\{0\}$: số $0$ là bội của mọi $n$, còn một số $x>0$ thì không phải là bội của $x+1$. 5. $18+15=33$, mà chỉ có ba mươi người khách, nên ít nhất ba người được đếm hai lần. Nhiều nhất là mười lăm, vì chỉ có mười lăm người đi ủng. 6. Khi $A=B$, hoặc khi một trong hai tập hợp rỗng. Nếu cả hai không rỗng, lấy $a\in A$ và $b\in B$. Khi đó $(a;b)\in B\times A$, nên $a\in B$ và $b\in A$. Điều này đúng với mọi $a$ và mọi $b$, nên $A=B$. 7. Cuốn thứ nhất thì không, nếu không nó lại thành bản danh sách ở 4.7. Đặt nó ở ngôi nhà bên cạnh thì ổn cả. Cuốn thứ hai thì được. Nó có nhắc đến chính mình thì đúng, mà không nhắc thì cũng đúng. Lời mô tả không quyết định được chuyện này.
:::

## Sổ tay của cả chương

| Truyện | Câu hỏi | Câu trả lời | Cẩn thận |
|---|---|---|---|
| 4.1 | Chiếc hộp biết gì? | Chỉ biết một thứ có trong hộp hay không | Ghi hai lần, trong hộp vẫn chỉ có một |
| 4.2 | Chiếc cúc có trong rương không? | $\in$ hỏi về một món, $\subseteq$ hỏi về một tập con | Hai tập hợp chỉ bằng nhau khi cả hai chiều đều đúng |
| 4.3 | Có hai chiếc hộp thì làm được gì? | Gộp lại, lấy phần chung, bỏ bớt | "Mọi thứ không nằm trong đó" cần có tập vũ trụ |
| 4.4 | Vì sao các luật đúng? | Mỗi luật là một luật logic về một món | "Không" biến "hoặc" thành "và" |
| 4.5 | Nếu có vô hạn chiếc hộp? | Ít nhất một, hoặc mọi | Hữu hạn hộp thì luôn có phần chung, tất cả cùng lúc thì có khi chẳng có gì |
| 4.6 | Có bao nhiêu tập con? | $2^n$, và tập rỗng cũng tính | $\{2,3\}$ quên thứ tự, $(2;3)$ thì nhớ |
| 4.7 | Lời mô tả nào cũng cho một tập hợp? | Không, nhưng được chọn ra từ một tập hợp đã có | Không tập hợp nào chứa được mọi thứ |

![Hình 6. Trong chương này, cái gì dựa trên cái gì.](figs/06-vi.svg)

::: {.verse}
**Chuyện những chiếc hộp**

| Hộp không kể chuyện dài dòng,
|     Chỉ nghe hỏi: có nằm trong hộp này?
| Cúc nằm hộp thiếc xưa nay,
|     Rương ghi hộp thiếc, nào hay cúc vào.
| Kệ dài chẳng rỗng hộp nào,
|     Mà chung một chỗ, tìm sao bây giờ?
| Mũ ba, hộp tám, đừng ngờ,
|     Kể luôn hộp rỗng đang chờ người ta.
| Có danh sách viết chẳng ra,
|     Vì không thể có, đâu là tại ai.
:::

## Cánh cửa tiếp theo

Sáu giờ thì xe đến. Có hai chiếc hộp được ngồi phía trước, cạnh bác lái xe, vì nhà hát cần chúng ngay tối hôm ấy. Trong hộp thứ nhất là những chiếc áo khoác. Trong hộp thứ hai là những tấm vé có đánh số. Bà Quonna đã kiểm tra cả hai, và cả hai bản danh sách đều đúng.

"Thế vé nào của áo nào?" bác lái xe hỏi.

Bà Quonna đọc bản thứ nhất. Bà Quonna đọc bản thứ hai. Cả hai bản đều chẳng nói một lời nào về chuyện ấy, và bà rút cả hai cây bút chì sau tai xuống. Hai chiếc hộp đã đóng xong. Làm sao nói được món nào trong hộp này thuộc về món nào trong hộp kia?
