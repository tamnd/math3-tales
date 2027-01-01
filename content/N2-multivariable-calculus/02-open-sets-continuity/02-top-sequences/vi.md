---
title: Tiếng chuông lại gần
form: 2
quote: "Tôi hỏi bữa tối bao giờ thì tới. Nó bảo nó đang tới, mỗi lúc một gần."
by: "Oliver, một chiều đói bụng"
---

Con dê chẳng bao giờ cho ai biết nó định đi đâu, nên muốn biết thì phải đoán qua tiếng chuông. Chuông đeo ở cổ nó. Lúc nó đi, chuông mắc vào chòm râu nên im thin thít. Mỗi khi nó dừng lại nghĩ ngợi, chuông kêu một tiếng.

Chiều hôm ấy con dê lại đi dạo trong sương. Bác chăn cừu cần biết nên mang cỏ khô ra đặt cạnh cây cọc của nó, hay cứ để cỏ trong kho đến sáng mai. Cây cọc ấy nằm trên hàng rào của đồng cỏ tròn, ở $(60;\ 80)$, tức là cách cọc giữa $60$ bước về phía đông và $80$ bước về phía bắc. "Nó mà về thì thế nào cũng đói," bác nói. "Nó không về thì cỏ ẩm hết vì sương."

Thế là cô bé Alice và cậu bạn Oliver ra ngoài nghe chuông.

## Hai người, một tiếng chuông

Có hai lối đi thẳng cắt nhau ở cọc giữa, một lối về phía đông, một lối về phía bắc. Alice đi trên lối phía đông cho đến khi nghe tiếng chuông ở đúng hướng bắc, rồi đếm xem mình đã cách cọc giữa bao nhiêu bước. Oliver đi trên lối phía bắc cho đến khi nghe tiếng chuông ở đúng hướng đông, rồi cũng đếm như vậy. Mỗi tiếng chuông cho họ hai con số, mà hai con số là một chỗ. Sau đó con dê lại đi, lại dừng, và lại một tiếng chuông.

| Tiếng chuông | Alice: bước về phía đông | Oliver: bước về phía bắc | Còn cách cọc của con dê |
|---:|---:|---:|---:|
| 1 | 0 | 40 | 72,1 |
| 2 | 30 | 60 | 36,1 |
| 3 | 40 | 70 | 22,4 |
| 4 | 45 | 75 | 15,8 |
| 5 | 48 | 77,5 | 12,3 |
| 6 | 50 | 78,75 | 10,1 |

Cột cuối lại là Pythagoras. Ở tiếng chuông 4, con dê còn thiếu $15$ bước về phía đông và $5$ bước về phía bắc, mà $\sqrt{15^2+5^2}\approx15{,}8$.

![Hình 1. Một tiếng chuông cho ta hai con số, và sáu tiếng chuông đầu tiên trên bản đồ. Nét đứt là hàng rào.](figs/01-vi.svg)

Alice thích những danh sách có quy luật. Số bước còn thiếu của Oliver cứ sau mỗi tiếng chuông lại giảm một nửa: $40$, $20$, $10$, $5$. Số bước còn thiếu của cô là $60$, $30$, $20$, $15$, $12$, $10$, tức là $60$ chia cho số thứ tự của tiếng chuông. Nếu con dê cứ giữ quy luật này thì tiếng chuông thứ $k$ vang lên ở chỗ

$$x_k=\Bigl(60-\frac{60}k;\ 80-\frac{80}{2^k}\Bigr)$$

Một danh sách vô tận các chỗ, có chỗ thứ nhất, thứ hai, thứ ba, ... gọi là một **dãy**. Dãy này không có chỗ cuối, và không tiếng chuông nào vang lên đúng ở cây cọc, vì cả hai số còn thiếu không bao giờ bằng $0$. Vậy con dê có đang về nhà không?

"Lần nào nó cũng gần hơn lần trước," Oliver nói, như thể vậy là xong. Bác chăn cừu chỉ tay vào màn sương, về phía bụi phỉ ở $(66;\ 88)$, bên kia hàng rào. Con dê cũng mỗi lúc một gần bụi phỉ: cách $81{,}6$ bước ở tiếng chuông đầu, $45{,}6$ bước ở tiếng thứ hai, $18{,}5$ bước ở tiếng thứ sáu. Nhưng nó sẽ không bao giờ đến cách bụi phỉ dưới $10$ bước. Mỗi lúc một gần thì chưa đủ. Phải gần đến mức nào người ta đòi cũng được.

## Trò chơi với những vòng tròn

Bác chăn cừu biến chuyện này thành một trò chơi. Bác ra một vòng tròn quanh cây cọc, nhỏ bao nhiêu tùy bác. Alice và Oliver phải đáp bằng số thứ tự của một tiếng chuông, sao cho từ tiếng ấy trở đi, mọi tiếng chuông đều vang lên bên trong vòng. Vòng nào họ cũng đáp được thì đúng là chuông đang về cây cọc.

| Bác ra vòng bán kính | Câu đáp | Vì sao |
|---:|---|---|
| 20 | từ tiếng thứ 4 | tiếng 3 còn cách 22,4 bước, tiếng 4 cách 15,8 bước |
| 10 | từ tiếng thứ 7 | tiếng 6 vẫn ở ngoài một chút, cách 10,1 bước |
| 1 | từ tiếng thứ 61 | ở tiếng 60, riêng phía đông đã thiếu 1 bước |

![Hình 2. Vòng 20 bước và vòng 10 bước quanh cây cọc của con dê. Từ một tiếng nào đó trở đi, mọi tiếng chuông đều ở trong vòng.](figs/02-vi.svg)

Trò chơi này lạ ở chỗ người đi trước là bác, và lần nào bác cũng thua. Nhưng có chắc là lần nào cũng thua không? Bác mới ra ba vòng, mà vòng thì có vô số. Alice bèn tìm một câu đáp dùng được cho mọi vòng. Ở tiếng chuông thứ $k$, phía đông thiếu $60/k$ bước, còn phía bắc thiếu $80/2^k$ bước, không bao giờ nhiều hơn $60/k$. Con dê có thể đi về phía đông trước rồi về phía bắc sau, nên nó cách cây cọc không quá $60/k+60/k=120/k$ bước. Nếu bác ra bán kính $r$ thì mọi tiếng chuông có số thứ tự lớn hơn $120/r$ đều ở trong vòng. Với bán kính $10$, cách tính này bảo "sau tiếng thứ $12$", trong khi từ tiếng thứ $7$ đã được rồi. Chẳng sao cả. Trò chơi chỉ đòi một câu đáp đúng, không đòi câu đáp sớm nhất.

Khi không ai nhìn thấy gì, "về đến nơi" nghĩa là như thế. Dãy $x_k$ có **giới hạn** $a$ nếu với mỗi vòng tròn quanh $a$, nhỏ đến mấy, mọi chỗ của dãy kể từ một số thứ tự nào đó đều nằm trong vòng. Ta cũng nói dãy **hội tụ** đến $a$, viết là $x_k\to a$. Chỉ hữu hạn tiếng chuông được phép ở ngoài, và vòng càng nhỏ thì số tiếng ở ngoài có thể càng nhiều.

Giới hạn chỉ có một mà thôi. Quanh hai chỗ khác nhau, ta vẽ được hai vòng nhỏ đến mức không chạm nhau, và các tiếng chuông về sau không thể cùng lúc ở trong cả hai vòng.

::: {.verse}
**Đố chuông**

| Bác đố vòng mười bước:
| "Từ tiếng bảy," đáp ngay.
| Bác đố vòng một bước:
| "Sáu mươi mốt đây này."
|
| Vòng nhỏ bằng chiếc bánh,
| Vòng nhỏ bằng hạt kê:
| "Phải chờ lâu hơn chút,
| Nhưng rồi chuông cũng về."
|
| Vòng nào cũng có số,
| Bác nghĩ mãi chưa ra
| Vòng nào cho dê lọt.
| Dê thì sắp tới nhà.
:::

## Oliver mang cỏ ra

Sau tiếng chuông thứ 10, Oliver hết kiên nhẫn. Số của cậu đã là $79{,}92$, nên với cậu thế là xong: phía bắc đã tới nơi, mà dê ở đâu thì phía bắc của dê ở đó. Cậu ôm cỏ khô ra cây cọc, đặt xuống, rồi cúi chào rất trịnh trọng.

Trước mặt cậu chẳng có ai. Con dê đang đứng cách đó sáu bước về phía tây, miệng không có cọng cỏ nào, vì số của Alice mới là $54$. Ở tiếng chuông thứ 10, phần của cô còn thiếu $60/10=6$ bước.

![Hình 3. Hai con số của tiếng chuông qua từng lần kêu. Mỗi số tiến đến giới hạn của riêng mình, nhanh chậm khác nhau.](figs/03-vi.svg)

Oliver sai vì trả lời thay cho cả hai người. Nhưng cậu đúng ở một điểm: có thể theo dõi riêng từng con số. Khoảng cách đến cây cọc là cạnh dài của một tam giác vuông, hai cạnh ngắn là phần còn thiếu về phía đông và phần còn thiếu về phía bắc. Cạnh dài không bao giờ ngắn hơn một trong hai cạnh kia, và không bao giờ dài hơn cả hai cộng lại. Vậy nếu khoảng cách tiến đến $0$ thì từng phần còn thiếu phải tiến đến $0$. Còn nếu cả hai phần còn thiếu tiến đến $0$ thì khoảng cách cũng phải theo. Một dãy các chỗ hội tụ khi và chỉ khi dãy các số thứ nhất hội tụ và dãy các số thứ hai hội tụ, và hai giới hạn ấy chính là hai tọa độ của chỗ giới hạn.

![Hình 4. Con dê ở tiếng chuông 4. Khoảng cách ít nhất bằng mỗi cạnh ngắn, và nhiều nhất bằng hai cạnh ngắn cộng lại.](figs/04-vi.svg)

Nếu con dê sống trên sườn núi thì có thể nhờ người thứ ba ghi độ cao, và điều trên vẫn đúng với ba con số. Bao nhiêu con số cũng vậy. Nhờ thế, mọi điều mà Chương 2 của tập N1 biết về giới hạn của dãy số đều dùng được ở đây, lần lượt cho từng tọa độ. Chẳng hạn, nếu một con dê khác đi đến chỗ $b$ trong khi con dê này đi đến $a$, thì điểm chính giữa hai tiếng chuông đi đến điểm chính giữa $a$ và $b$.

## Buổi chiều phân vân

Chiều hôm sau, con dê muốn hai thứ cùng một lúc: cây sồi ở $(0;\ 30)$ và cây táo ở $(0;\ -30)$. Alice ghi được $60;\ 30;\ 20;\ 15;\ 12;\ 10$, tức là $60/k$, tiến đến $0$. Oliver ghi được $-30;\ 30;\ -30;\ 30;\ -30;\ 30$ và phải chạy bở hơi tai.

![Hình 5. Buổi chiều thứ hai. Con dê qua lại giữa hai cây, và dãy không có giới hạn.](figs/05-vi.svg)

Biết đâu tiếng chuông này vẫn có giới hạn mà ta chưa nhận ra? Không có, và bác chăn cừu chỉ cần một vòng tròn để chứng tỏ điều đó. Từ mỗi tiếng chuông đến tiếng kế tiếp, con dê đi ít nhất $60$ bước. Nhưng hai chỗ cùng nằm trong một vòng bán kính $10$ thì cách nhau chưa đến $20$ bước. Vậy dù bác vẽ vòng bán kính $10$ ở đâu, hai tiếng chuông liền nhau cũng không bao giờ cùng ở trong vòng, nên không thể có chuyện "từ một tiếng nào đó trở đi, mọi tiếng đều ở trong vòng". Dãy không có giới hạn gọi là dãy **phân kỳ**. Phân kỳ không có nghĩa là chạy đi thật xa. Dãy này suốt đêm vẫn quanh quẩn gần giữa đồng cỏ.

Vậy mà vẫn có thứ đến nơi. Chỉ giữ lại những tiếng chuông mang số chẵn: chúng tiến đến cây sồi. Những tiếng mang số lẻ thì tiến đến cây táo. Giữ lại vô số tiếng chuông của một dãy, theo đúng thứ tự cũ, ta được một **dãy con**. Nếu cả dãy có giới hạn thì mọi dãy con đều có cùng giới hạn ấy, vì những tiếng chuông về sau của dãy con cũng là những tiếng chuông về sau của dãy. Vì thế, chỉ cần hai dãy con có giới hạn khác nhau là biết ngay cả dãy không có giới hạn.

## Lúc nào cũng ở trong, rồi ra tới rào

Bác chăn cừu để ý một điều ở buổi chiều đầu tiên. Tiếng chuông nào cũng vang lên bên trong đồng cỏ, cách cọc giữa chưa đến $100$ bước. Vậy mà cái chỗ mà chuông tiến đến lại nằm trên hàng rào. Nếu đồng cỏ không kể rào thì ở tiếng chuông nào con dê cũng thuộc đồng cỏ, còn giới hạn thì không.

Với một **tập đóng**, tức là tập hợp giữ toàn bộ biên của mình, chuyện ấy có xảy ra được không? Giả sử mọi tiếng chuông đều ở trong một tập đóng mà giới hạn lại ở ngoài. Ở truyện 2.1 ta đã thấy, một chỗ nằm ngoài tập đóng thì có một sợi dây quây quanh mà không chạm vào tập hợp. Nhưng những tiếng chuông về sau phải ở trong vòng dây ấy, và chúng lại thuộc tập hợp. Hai điều này không thể cùng đúng. Vậy tập đóng giữ lại giới hạn của mọi dãy nằm trong nó.

Chiều ngược lại cũng đúng, nhờ vậy ta có một phép thử. Nếu có một chỗ trên biên mà tập hợp không giữ, hãy chọn một chỗ thuộc tập hợp trong vòng bán kính $1$ quanh chỗ ấy, một chỗ nữa trong vòng bán kính $\frac12$, một chỗ nữa trong vòng bán kính $\frac13$, ... Lúc nào cũng chọn được, vì biên nghĩa là như thế. Ta có ngay một dãy trong tập hợp mà giới hạn thì không thuộc tập hợp. Vậy một tập hợp là đóng khi và chỉ khi không dãy nào ở trong nó lọt được ra một giới hạn ở ngoài.

![Hình 6. Bên trái: mọi tiếng chuông ở trong đồng cỏ không kể rào, còn giới hạn thì không. Bên phải: nếu tập hợp là đóng thì giới hạn ở ngoài sẽ có một vòng dây không chứa tiếng chuông nào.](figs/06-vi.svg)

## Khi không ai biết chỗ đến

Còn một câu hỏi nữa, và đó là câu hỏi của bác chăn cừu. Giả sử ta không biết có cây cọc nào cả, chỉ có những tiếng chuông. Liệu ta có còn nói được rằng chuông đang tiến đến một chỗ nào đó không?

Oliver đề nghị so mỗi tiếng chuông với tiếng kế tiếp. Nếu quãng đường giữa hai tiếng liền nhau ngắn lại đến mức nào cũng được, thì hẳn con dê sắp đến nơi. Nghe rất có lý. Nhưng thử cho con dê đi thẳng về phía đông, lần đầu $1$ bước, rồi $\frac12$, rồi $\frac13$, rồi $\frac14$ bước. Ta có $\frac13+\frac14$ lớn hơn $\frac12$. Bốn quãng tiếp theo cộng lại cũng lớn hơn $\frac12$, vì quãng nào cũng ít nhất là $\frac18$. Tám quãng sau nữa cũng vậy, mười sáu quãng sau nữa cũng vậy. Các quãng đường ngắn lại đến mức nào cũng được, mà con dê thì vượt qua mọi gốc cây trên núi.

![Hình 7. Các quãng đường 1, 1/2, 1/3, ... Gộp 2, 4, rồi 8 quãng thì lần nào cũng dài hơn 1/2, nên con đường này không có điểm dừng.](figs/07-vi.svg)

Phải so mỗi tiếng chuông về sau với mọi tiếng chuông khác về sau, chứ không chỉ với tiếng liền kề. Một dãy gọi là **dãy Cauchy** nếu với mỗi khoảng cách, nhỏ đến mấy, mọi tiếng chuông kể từ một số thứ tự nào đó đều cách nhau ít hơn khoảng ấy. Khi đó dãy chắc chắn hội tụ, dù chưa ai gọi được tên chỗ đến. Lý do là các số của Alice và các số của Oliver khi ấy cũng lập thành dãy Cauchy, mà dãy số Cauchy thì có giới hạn, vì trục số không có lỗ hổng. Điều cuối cùng này chúng ta mượn từ Chương 3 của tập N1. Khi cây cọc khuất trong sương thì đó là một chỗ dựa tốt.

## Con đường đã đi

| Tiếng chuông | Số của Alice | Số của Oliver | Giới hạn |
|---|---|---|---|
| Buổi chiều đầu | $60-60/k$, tiến đến 60 | $80-80/2^k$, tiến đến 80 | cây cọc $(60;\ 80)$ |
| Buổi chiều thứ hai | $60/k$, tiến đến 0 | $-30;\ 30;\ -30;\ \ldots$ | không có |
| Chỉ các tiếng số chẵn của buổi ấy | tiến đến 0 | luôn là 30 | cây sồi $(0;\ 30)$ |
| Các quãng 1, 1/2, 1/3, ... | vượt qua mọi số | luôn là 0 | không có |

![Hình 8. Cần hỏi gì ở một tiếng chuông, và theo thứ tự nào.](figs/08-vi.svg)

Nhân tiện xin kể nốt: buổi chiều đầu tiên ấy con dê vẫn được ăn cỏ. Nó dừng cách bó cỏ sáu bước, đúng như danh sách quy định, rồi vươn cổ bước tới. Không ai bắt được một con dê phải làm dãy.

Chiều thứ ba, con dê chẳng có dự định gì. Nó lang thang chỗ này chỗ kia rồi quay lại, và tiếng chuông không theo một quy luật nào. Alice chỉ biết đúng một điều: không tiếng nào vang lên từ bên ngoài hàng rào. Chừng ấy đã đủ để nói rằng ở một nơi nào đó trong đồng cỏ, các tiếng chuông phải chen chúc vào nhau chưa? Đó là chuyện của truyện sau.

## Bí mật toán học

> **Giới hạn:** $x_k\to a$ nghĩa là với mỗi $\varepsilon>0$ có một số $N$ sao cho $\lVert x_k-a\rVert<\varepsilon$ với mọi $k\ge N$. Có nhiều nhất một chỗ $a$ như thế.
>
> **Từng tọa độ một:** một dãy trong $\mathbb R^n$ hội tụ đến $a$ khi và chỉ khi mỗi tọa độ trong $n$ tọa độ của dãy hội tụ đến tọa độ tương ứng của $a$.
>
> **Dãy con:** nếu $x_k\to a$ thì mọi dãy con đều hội tụ đến $a$.
>
> **Tập đóng:** $A$ là tập đóng khi và chỉ khi giới hạn của mọi dãy hội tụ trong $A$ đều thuộc $A$. Bao đóng $\overline A$ là tập hợp tất cả các giới hạn của những dãy trong $A$.
>
> **Dãy Cauchy:** nếu với mỗi $\varepsilon>0$ có một số $N$ sao cho $\lVert x_k-x_m\rVert<\varepsilon$ với mọi $k,m\ge N$, thì dãy hội tụ trong $\mathbb R^n$.

Cách đọc các ký hiệu: $x_k$ là chỗ thứ $k$ của dãy. Chữ cái Hy Lạp $\varepsilon$, đọc là ép-xi-lon, là bán kính mà bác chăn cừu ra, còn $N$ là số thứ tự trong câu đáp. Số $N$ được phép phụ thuộc vào $\varepsilon$, vì bác ra trước. Tọa độ là một trong các con số ghi một chỗ: phía đông, phía bắc, độ cao. Ký hiệu $\lVert\cdot\rVert$ là khoảng cách của Chương 1. Hai cách đo kia ở chương ấy cho cùng những giới hạn này, vì trong hình tròn nhỏ có hình vuông nhỏ hơn, và trong hình vuông nhỏ có hình tròn nhỏ hơn.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Giới hạn | Bác chăn cừu ra một vòng, hai bạn đáp một số | Nói được "sắp đến nơi" mà không cần thấy lúc đến |
| Từng tọa độ một | Alice trên một lối, Oliver trên một lối | Đổi câu hỏi về các chỗ thành câu hỏi về các số |
| Phân kỳ | Qua lại giữa hai cây | Nhớ rằng không có giới hạn không có nghĩa là ở rất xa |
| Dãy con | Chỉ giữ các tiếng số chẵn | Tìm ra phần có đến nơi |
| Tập đóng và giới hạn | Con dê lọt ra tới hàng rào | Thử xem một tập hợp có đóng không |
| Dãy Cauchy | Mọi tiếng chuông về sau đều gần nhau | Chứng minh có giới hạn mà không cần biết chỗ đến |

## Thử nghĩ xem

1. Một con dê khác lần lượt rung chuông ở $(1;\ 0)$, $(0;\ \frac12)$, $(-\frac13;\ 0)$, $(0;\ -\frac14)$, rồi cứ như vậy đi vòng quanh cọc giữa. Tiếng chuông của nó có giới hạn không? Nếu vòng có bán kính $\frac1{10}$ thì câu đáp là gì?
2. Bác chăn cừu nhổ cọc giữa ra khỏi đồng cỏ đóng của mình. Phần còn lại có đóng không?
3. Một dãy có hai dãy con cùng tiến đến chỗ $a$. Cả dãy có nhất định phải tiến đến $a$ không?

::: {.answers}
**Lời giải.** 1. Có, giới hạn là cọc giữa. Tiếng chuông thứ $k$ cách cọc $\frac1k$ bước. Tiếng thứ 10 cách đúng $\frac1{10}$, không nhỏ hơn $\frac1{10}$, nên câu đáp là "từ tiếng thứ 11". 2. Không. Các chỗ $(1;\ 0)$, $(\frac12;\ 0)$, $(\frac13;\ 0)$, ... đều thuộc phần còn lại, còn giới hạn của chúng là cọc giữa thì không. 3. Không nhất định. Có thể có những tiếng chuông không thuộc dãy con nào trong hai dãy con ấy. Ở buổi chiều thứ hai, các tiếng số $2, 6, 10, \ldots$ và các tiếng số $4, 8, 12, \ldots$ đều tiến đến cây sồi, còn các tiếng số lẻ thì không. Nếu mỗi tiếng chuông đều thuộc một trong hai dãy con thì câu trả lời là có.
:::

## Ghi chú lịch sử

**Ai nghĩ ra trước?** Loại dãy ở cuối truyện mang tên Augustin-Louis Cauchy. Nhưng năm 1817, bốn năm trước Cauchy, Bernard Bolzano đã công bố một bài có cùng ý tưởng ấy. Ít người để ý, và mãi đến sau khi ông mất, các ý tưởng của ông mới được biết đến rộng rãi. Cái tên cũng ra đời muộn: năm 1906 Maurice Fréchet viết về "các điều kiện của Cauchy", và cụm từ tiếng Anh "Cauchy sequence" được tìm thấy trong một bài báo năm 1920.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Bernard Bolzano", MacTutor; J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", MacTutor.*

**Một điểm giữa đầm lầy.** Năm 1824, nhà thiên văn J. L. Tiarks và người đo đạc David Thompson phải chọn ra điểm xa nhất về phía tây bắc của hồ Lake of the Woods, vì biên giới giữa Canada và Hoa Kỳ đi qua đó. Điểm ấy rơi vào giữa đầm lầy, không dựng được mốc nào lâu bền. Người ta đành quan sát các vì sao ở một chỗ cách đó chừng 4600 feet về phía nam, rồi xếp ở đấy một chồng gỗ cao 12 feet. Cũng như cây cọc của con dê trong sương, điểm thật chỉ được biết qua khoảng cách và hướng.

*Nguồn: E. M. Douglas, "Boundaries, Areas, Geographic Centers and Altitudes of the United States", U.S. Geological Survey Bulletin 817, 1930.*
