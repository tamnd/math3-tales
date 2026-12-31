---
title: Những gì còn lại trong nhà
form: 2
quote: "Chưa bao giờ trong tôi lại có nhiều chỗ đến thế."
by: "Ngôi nhà, hôm thứ Bảy"
---

Ông khách có ba chiếc mũ đã đi từ hôm thứ Sáu, dưới nách cắp cái hộp dẹt màu xám. Người khuân vác còn thắt cho nó một cái nơ. Ba chiếc mũ thì nằm lại ở bậc thang cuối cùng.

Ngoài ra còn ít dây, vài chiếc tách và rất nhiều sàn nhà. Sáu giờ tối xe mới đến lấy các hộp, rồi ngôi nhà sẽ đứng dậy đi theo sau. Từ giờ đến lúc ấy bà Quonna chẳng còn gì để gói, nên bà trèo lên đứng trên cuộn hợp đồng, mặt buồn thiu. "Thế thì ta dùng những thứ đang có," Alice nói. Cô đang nghĩ đến ba thí nghiệm, bảy câu đố, và một trang giấy đủ chỗ cho cả chương.

![Hình 1. Sáng thứ Bảy. Mọi thứ khác đã nằm trong hộp.](figs/01-vi.svg)

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: bốn vòng dây

Bạn cần bốn vòng dây, một cái bàn và một nắm hạt đậu. Không có dây thì úp cốc, úp chén mà vẽ vòng tròn cũng được.

Ở 4.3, ba cái vòng chia sàn nhà thành tám chỗ, vì mỗi món trả lời ba lần, có hoặc không. Với bốn vòng thì phải có $2\cdot2\cdot2\cdot2=16$ chỗ. Bạn hãy đặt bốn vòng thật tròn, rồi thả một hạt đậu vào mỗi chỗ tìm được. Phần sàn bên ngoài cũng tính là một chỗ. Bạn cần bao nhiêu hạt?

Oliver dùng mười bốn hạt, xê dịch một vòng, rồi dùng mười ba hạt. Lần sau lại mười bốn. Cậu tin chắc là mình chỉ kém may.

![Hình 2. Bên trái là bốn vòng tròn với 14 chỗ. Bên phải là bốn vòng dài với đủ 16 chỗ. Các vòng trắng nhỏ: bên trái là chỗ vòng 4 cắt ba vòng kia, bên phải là chỗ vòng 3 và vòng 4 cắt nhau.](figs/02-vi.svg)

Chẳng phải tại vận may. Hai vòng tròn khác nhau cắt nhau ở nhiều nhất hai điểm. Vì vậy vòng thứ tư gặp ba vòng kia ở nhiều nhất sáu điểm, và các điểm ấy cắt nó thành nhiều nhất sáu khúc. Ở hình bên trái, đó là những vòng trắng nhỏ trên vòng 4. Mỗi khúc chạy qua một chỗ cũ từ mép này sang mép kia, như bức tường ngăn đôi căn phòng, và chia chỗ ấy làm hai. Tám chỗ cũ thêm sáu chỗ mới là mười bốn.

| Số vòng | Số chỗ cần có | Nhiều nhất với vòng tròn |
|---|---|---|
| $1$ | $2$ | $2$ |
| $2$ | $4$ | $2+2=4$ |
| $3$ | $8$ | $4+4=8$ |
| $4$ | $16$ | $8+6=14$ |
| $5$ | $32$ | $14+8=22$ |

Nhưng có ai bảo vòng phải tròn đâu. Bạn hãy kéo dài các vòng dây ra, như bên phải hình vẽ. Hai vòng dài có thể cắt nhau ở bốn điểm, như vòng 3 và vòng 4 ở đó, và thế là đủ chỗ cho cả mười sáu trường hợp. Hình có bốn vòng tròn bỏ sót hai trường hợp mà không báo cho bạn biết. Bên trái chẳng có chỗ nào cho một món nằm trong vòng 1 và vòng 3 mà không nằm trong vòng nào khác.

### Thí nghiệm thứ hai: mỗi lần một chiếc mũ

Ba chiếc mũ có tám hộp, từ $\varnothing$ đến $\{1,2,3\}$. Bạn bắt đầu với đầu trần. Mỗi bước đội thêm một chiếc hoặc bỏ ra một chiếc. Có thể đi qua cả tám trạng thái, mỗi trạng thái đúng một lần, rồi bước cuối cùng lại về đầu trần không? Không có mũ thì dùng ba đồng xu: mặt ngửa nghĩa là đang đội.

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

Từ $\{3\}$ thêm một bước là về $\varnothing$. Lời giải này không phải mò mà ra. Bốn trạng thái đầu là đường đi cho hai chiếc mũ. Sau đó đội mũ ngủ lên, rồi đi lại đường ấy theo chiều ngược. Vì thế có đường đi cho ba mũ thì có đường đi cho bốn mũ, và cứ thế với mọi số mũ.

![Hình 4. Đường đi qua tám hộp. Giữa hai hộp cạnh nhau chỉ có một chiếc mũ thay đổi.](figs/04-vi.svg)

Bây giờ là câu khó hơn. Có thể bắt đầu với đầu trần, qua đủ tám trạng thái, và kết thúc với *đúng hai* chiếc mũ không? Oliver thử suốt mười lăm phút. Alice thì đếm số bước. Tám trạng thái cần bảy bước. Mỗi bước làm số mũ thay đổi một đơn vị, nên chẵn thành lẻ, lẻ thành chẵn. Lúc đầu có $0$ chiếc, là số chẵn, nên sau bảy bước số mũ là lẻ, mà hai thì không lẻ. Vậy không có đường đi nào như thế.

### Thí nghiệm thứ ba: bản danh sách ở ngoài

Bạn lấy ba hay bốn bản danh sách và tùy ý chọn xem bản nào ghi tên bản nào. Rồi lật ngược đường chéo để được bản mới, như ở 4.7. Hãy thử chọn sao cho bản mới trùng với một trong các bản cũ. Trên giấy thì cần bút chì và cục tẩy. Trên màn hình thì chạm vào một ô của bảng, dấu chấm sẽ hiện ra hoặc mất đi.

::: {.play #own-name}
![Hình 5. Bốn bản danh sách và bản mới. Nó khác từng bản ở ô nằm trên đường chéo.](figs/05-vi.svg)

Trên giấy: kẻ một cái bảng, mỗi bản danh sách có một hàng và một cột, rồi chấm vào những ô bạn thích. Hàng mới có chấm ở đúng những chỗ mà đường chéo không có.
:::

Trong hình có bốn bản danh sách.

| Bản | Nó ghi tên | Có ghi tên chính mình không? | Có trên bản mới không? |
|---|---|---|---|
| A | B | không | có |
| B | A, B | có | không |
| C | A, C, D | có | không |
| D | chẳng bản nào | không | có |

Bản mới ghi tên A và D. Trong bốn bản kia không bản nào như thế. Bạn chấm cách khác cũng không thành, vì lí do đã nói ở 4.7: bản mới khác bản thứ nhất ở ô thứ nhất, khác bản thứ hai ở ô thứ hai, và cứ thế cho đến bản cuối cùng.

Có *một bản nào đó* bị thiếu thì cũng chẳng lạ: với bốn cái tên, có thể lập $2^4=16$ bản danh sách khác nhau, mà trong tập hồ sơ chỉ có bốn bản. Đường chéo làm được nhiều hơn. Nó chỉ ra hẳn một bản bị thiếu, và để biết điều đó, bạn chỉ cần xem bốn ô của bảng.

Có thể chữa bằng cách cho bản mới vào tập hồ sơ không? Được chứ. Khi ấy cái bảng có thêm hàng thứ năm và cột thứ năm, và lại có một bản mới không nằm trong đó. Trên giấy thì bạn kẻ thêm hàng và cột, còn trên màn hình có một nút làm việc này cho bạn.

## Câu đố

1. Cho $A=\{1,\{1\},\{2\}\}$. Những câu nào đúng: $1\in A$, $\{1\}\in A$, $\{1\}\subseteq A$, $2\in A$, $\{\{2\}\}\subseteq A$, $\{2\}\subseteq A$?
2. Oliver muốn chứng minh: nếu $A\cup C=B\cup C$ thì $A=B$. Cậu viết: *(a) Lấy $x\in A$. (b) Khi đó $x\in A\cup C$. (c) Do đó $x\in B\cup C$. (d) Do đó $x\in B$.* Dòng nào sai? Hãy cho một phản ví dụ. Nếu biết thêm $A\cap C=B\cap C$ thì sao?
3. Có phải $\mathcal P(A)\cap\mathcal P(B)=\mathcal P(A\cap B)$ với mọi tập hợp không? Thay bằng dấu $\cup$ thì có còn đúng không?
4. Với $n=1,2,3,\ldots$, gọi $M_n$ là tập hợp mọi số tự nhiên là bội của $n$. Hãy tìm hợp và giao của tất cả các $M_n$.
5. Trong ba mươi người khách có mười tám người mang ô, mười lăm người đi ủng. Ít nhất có bao nhiêu người vừa mang ô vừa đi ủng? Nhiều nhất là bao nhiêu?
6. Khi nào thì $A\times B=B\times A$?
7. Một thư viện có cuốn mục lục ghi đúng những cuốn sách trong thư viện mà không nhắc đến chính mình. Cuốn mục lục cũng là một cuốn sách. Nó có được đứng trong thư viện không? Còn cuốn mục lục ghi đúng những cuốn *có* nhắc đến chính mình thì sao?

::: {.answers}
**Lời giải 1.** Câu thứ nhất, thứ hai, thứ ba và thứ năm. Số $1$ và hộp $\{1\}$ đều nằm trong $A$, nên $\{1\}$ vừa là phần tử, vừa là tập con. Số $2$ không nằm rời trong $A$, nên câu thứ tư và câu thứ sáu sai.

**Lời giải 2.** Dòng (d), vì có thể $x$ chỉ đến từ $C$. Phản ví dụ: $A=\{1\}$, $B=\varnothing$, $C=\{1\}$. Có thêm đẳng thức thứ hai thì đúng là $A=B$. Lấy $x\in A$. Nếu $x$ cũng thuộc $C$ thì $x\in A\cap C=B\cap C$, nên $x\in B$. Nếu $x$ không thuộc $C$ thì dòng (d) đúng. Chiều từ $B$ sang $A$ cũng làm như vậy.

**Lời giải 3.** Câu đầu đúng: một tập hợp vừa là tập con của $A$, vừa là tập con của $B$ khi và chỉ khi mỗi phần tử của nó thuộc cả hai. Với dấu $\cup$ thì không đúng cho mọi tập hợp. Khi $A=\{1\}$ và $B=\{2\}$, tập hợp $\{1,2\}$ là tập con của $A\cup B$, nhưng không phải tập con của $A$, cũng không phải tập con của $B$.

**Lời giải 4.** Hợp là $\mathbb N$, vì riêng $M_1$ đã là cả $\mathbb N$. Giao là $\{0\}$. Số $0$ là bội của mọi $n$. Còn một số $x>0$ thì không thuộc $M_{x+1}$, vì sau số $0$, bội nhỏ nhất của $x+1$ là chính $x+1$, mà số đó lớn hơn $x$.

**Lời giải 5.** Ít nhất ba người, vì $18+15=33$ mà chỉ có ba mươi người khách. Nhiều nhất mười lăm người, vì chỉ có chừng ấy người đi ủng. Cả hai trường hợp đều xảy ra được. Với ba người: $15$ người chỉ mang ô, $12$ người chỉ đi ủng, $3$ người có cả hai. Với mười lăm người: $3$ người chỉ mang ô, $15$ người có cả hai, và $12$ người bị ướt.

**Lời giải 6.** Khi $A=B$, hoặc khi một trong hai tập hợp rỗng. Nếu cả hai không rỗng, lấy $a\in A$ và $b\in B$. Khi đó $(a;b)\in A\times B=B\times A$, nên $a\in B$ và $b\in A$. Điều này đúng với mọi $a$ và mọi $b$, nên $A=B$.

**Lời giải 7.** Cuốn thứ nhất thì không được: đặt vào đó, nó lại thành bản danh sách ở 4.7. Đặt nó ở ngôi nhà bên cạnh thì ổn cả. Cuốn thứ hai thì được. Nó có nhắc đến chính mình thì đúng, mà không nhắc thì cũng đúng. Lời mô tả không quyết định được chuyện này.
:::

## Sổ tay của cả chương

| Truyện | Câu hỏi | Câu trả lời | Cẩn thận |
|---|---|---|---|
| 4.1 | Chiếc hộp biết gì? | Chỉ biết một thứ có trong hộp hay không | Ghi hai lần, trong hộp vẫn chỉ có một |
| 4.2 | Chiếc cúc có trong rương không? | $\in$ hỏi về một món, $\subseteq$ hỏi về mọi món của một hộp | Hai tập hợp chỉ bằng nhau khi cả hai chiều đều đúng |
| 4.3 | Có hai chiếc hộp thì làm được gì? | Gộp cả hai, lấy phần chung, hoặc lấy hộp này mà bỏ những món có trong hộp kia | "Mọi thứ không nằm trong đó" cần có tập vũ trụ |
| 4.4 | Vì sao các luật đúng? | Mỗi luật là một luật logic về một món | "Không" biến "hoặc" thành "và" |
| 4.5 | Nếu có vô hạn hộp? | Trong ít nhất một hộp, hoặc trong mọi hộp | Lấy hữu hạn hộp thì có thể lần nào cũng có phần chung, mà lấy tất cả thì chẳng còn gì chung |
| 4.6 | Có bao nhiêu tập con? | $2^n$, và tập rỗng cũng tính | $\{2,3\}$ quên thứ tự, $(2;3)$ thì nhớ |
| 4.7 | Lời mô tả nào cũng cho một tập hợp? | Không, nhưng được chọn ra từ một tập hợp đã có | Không tập hợp nào chứa được mọi thứ |

![Hình 6. Trong chương này, cái gì dựa trên cái gì.](figs/06-vi.svg)

::: {.verse}
**Chuyện những chiếc hộp**

| Hộp không kể chuyện dài dòng,
|     Chỉ nghe hỏi: có nằm trong hộp này?
| Cúc nằm hộp thiếc xưa nay,
|     Rương ghi hộp thiếc, nào hay cúc vào.
| Tìm trong dãy hộp trên cao,
|     Hạt chung mọi hộp, chỗ nào cũng không.
| Tính luôn bức vách phía trong,
|     Thì đinh trên vách là chung cả hàng.
| Mũ ba, hộp tám, rõ ràng,
|     Hộp không mũ cũng đàng hoàng có tên.
| Một danh sách viết chẳng nên,
|     Vì không thể có, đừng phiền hỏi ai.
:::

## Cánh cửa tiếp theo

Sáu giờ thì xe đến, ngôi nhà khép cửa sổ và vươn vai cho giãn cầu thang. Có hai chiếc hộp được ngồi phía trước, cạnh bác lái xe, vì nhà hát cần chúng ngay tối hôm ấy. Trong hộp thứ nhất là áo khoác, trong hộp thứ hai là những tấm vé có đánh số, và cả hai bản danh sách đều đúng.

"Thế vé nào của áo nào?" bác lái xe hỏi.

Bà Quonna đọc bản thứ nhất. Bà Quonna đọc bản thứ hai. Cả hai bản đều chẳng nói một lời nào về chuyện ấy, và bà rút cả hai cây bút chì sau tai xuống. Hai chiếc hộp đã đóng xong. Làm sao nói được món nào trong hộp này thuộc về món nào trong hộp kia?
