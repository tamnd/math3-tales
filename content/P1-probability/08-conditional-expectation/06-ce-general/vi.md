---
title: Trung bình theo những gì nhìn thấy
form: 2
quote: "Tôi là kẻ cuối cùng được nhìn chỗ nước ấy thật gần, vậy mà chẳng ai hỏi tôi đoán mấy."
by: "Con mèo, lông đã khô"
---

Từ hôm con mèo rơi vào, nắp thùng nước mưa được bắt vít chặt. Thùng cao $100$ xăng-ti-mét, chỉ nửa trên có ô kính. Nước cao $80$ thì đọc được $80$. Nước thấp hơn $50$ thì chỉ thấy một ô kính khô, đằng sau là gỗ. Sáng nào bác làm vườn cũng cần biết còn bao nhiêu nước cho mấy cây non, và Oliver giữ cuốn sổ ghi. Ba buổi sáng đầu thì dễ. Sáng thứ tư, ô kính khô. Oliver ghi "không có gì". Bác làm vườn gạch đi, bảo không ai tưới cây bằng chữ, mà dòng để trống bác cũng không chịu. Phải ghi số nào vào sổ?

![Hình 1. Hai buổi sáng bên thùng nước. Buổi thứ hai ô kính không thấy nước, mà sổ vẫn đòi một con số.](figs/01-vi.svg)

## Ô kính trống cũng là một tin

Trước khi nắp bị bắt vít, bác làm vườn đã đo suốt một mùa hè, và thấy nước cao hay thấp cũng nhiều ngang nhau. Vì thế ta giả định rằng nếu bốc thăm một buổi sáng bất kỳ thì mọi mực nước từ $0$ đến $100$ có khả năng như nhau. Đó là phân phối đều ở Chương 6. Đây là một giả định về riêng cái thùng này.

Oliver định ghi $50$, trung bình của mọi buổi sáng. Cậu bảo không thấy gì thì là không biết gì. Nhưng cậu có biết. Sáng nào nước cao $70$ thì cậu đã thấy nước. Chỉ còn lại những buổi sáng từ $0$ đến $50$, khả năng như nhau, trung bình là $25$. Thế là cuốn sổ có một quy tắc: thấy nước thì ghi mực nước, ô kính khô thì ghi $25$.

![Hình 2. Số ghi trong sổ theo mực nước thật. Khi ô kính khô, sổ ghi dư ở những sáng nước thấp và ghi thiếu ở những sáng còn lại, hai tam giác bằng nhau.](figs/02-vi.svg)

Con số thì tìm ra rồi, nhưng Alice muốn biết đó là kiểu tính nào. Với các loại đất, lời mách nào cũng có xác suất lớn hơn $0$, và ta chia cho nó. Với chùm hoa, từng cân nặng riêng lẻ có xác suất $0$, và ta cắt một lát. Cái thùng thì có cả hai. "Khô" có xác suất $1/2$, còn "đúng $80$" có xác suất $0$. Thùng sau biết đâu lại có ô kính tròn. Chẳng lẽ mỗi cái thùng phải nghĩ ra một cách tính mới?

## So các tổng

Có một phép thử không hỏi con số được tìm ra bằng cách nào. Ở câu chuyện thứ ba, bác làm vườn san đều số giỏ trong từng loại đất mà tổng vẫn giữ nguyên. Ở đây ta cũng so các tổng.

Hãy chọn một câu hỏi mà đứng ở ô kính là trả lời được, chẳng hạn "Kính có khô không?". Những sáng trả lời "có" thì ta ghi mực nước, những sáng khác ghi $0$. Một nửa số buổi sáng được tính, và nước trong những sáng ấy trung bình là $25$. Chia đều cho mọi buổi sáng thì được $\tfrac12\cdot25=12{,}5$ xăng-ti-mét. Cũng những sáng ấy, sổ lần nào cũng ghi $25$, và cũng ra $12{,}5$. Nếu ghi $50$ như Oliver thì sổ ra $\tfrac12\cdot50=25$, gấp đôi chỗ nước có thật.

Ta gọi con số này là tổng ứng với câu hỏi $A$, viết là $E[Y;A]$. Bao giờ nó cũng được chia đều cho mọi buổi sáng, kể cả những sáng ghi $0$. Chữ $Y$ ở đây là mực nước, và nói chung là con số ta muốn biết.

| Câu hỏi $A$ | Xác suất trả lời "có" | Tổng của nước, $E[Y;A]$ | Tổng của sổ ghi 25 | Tổng của sổ ghi 50 |
|---|---:|---:|---:|---:|
| Kính có khô không? | 1/2 | 12,5 | 12,5 | 25 |
| Có thấy nước không? | 1/2 | 37,5 | 37,5 | 37,5 |
| Có cao hơn 80 không? | 1/5 | 18 | 18 | 18 |
| sáng nào cũng tính | 1 | 50 | 50 | 62,5 |

Ở dòng thứ hai, mực nước trung bình là $75$, ở dòng thứ ba là $90$. Sổ ghi $25$ khớp với nước ở mọi dòng.

Trong bảng thiếu một câu: "Nước có thấp hơn $10$ không?". Tổng của nước là $\tfrac1{10}\cdot5=0{,}5$ xăng-ti-mét, còn theo sổ là $\tfrac1{10}\cdot25=2{,}5$. Sổ sai. Nhưng đứng ở ô kính thì không ai trả lời được câu này, nên ta không đem nó ra hỏi.

Giờ có thể nói phỏng đoán tốt nhất là gì mà chưa cần nói cách tìm nó. Ở câu chuyện trước, $g$ là quy tắc trên tấm thẻ của bà đan giỏ. Ở đây $g$ là quy tắc của cuốn sổ. Nó phải thỏa hai điều kiện.

1. Nó chỉ dùng những gì nhìn thấy.
2. Với mọi câu hỏi $A$ mà nhìn qua ô kính là trả lời được, $E[g;A]=E[Y;A]$.

Quy tắc như thế gọi là kỳ vọng có điều kiện khi biết những gì nhìn thấy. Oliver đọc hai dòng ấy hai lượt rồi than rằng chẳng thấy bảo phải tìm bằng cách nào cả. Alice thì nghĩ hay chính là ở chỗ đó.

Cần cả hai điều kiện. Bỏ điều thứ nhất đi thì có người sẽ đòi sáng nào cũng ghi mực nước thật. Khi ấy tổng nào cũng khớp, nhưng những sáng kính khô có ai đọc được mực nước thật mà ghi.

## Tám câu hỏi trong vườn táo

Định nghĩa mới thì phải trả lại đúng các số cũ. Ai nghe được cây mọc trên đất nào thì trả lời được tám câu hỏi. Với mỗi loại đất ta chọn xem nó có được tính là "có" hay không, và $2\cdot2\cdot2=8$. Trong tám câu ấy, một câu lúc nào cũng trả lời "có", một câu lúc nào cũng trả lời "không".

![Hình 3. Tám câu hỏi mà lời mách về đất trả lời được. Ở dưới mỗi câu là số giỏ của những cây được trả lời "có".](figs/03-vi.svg)

Ta đem tấm thẻ của bà đan giỏ ra thử cùng hai tấm khác. Bảng dưới ghi số giỏ của những cây được trả lời "có", đem chia cho $20$ thì ra các tổng $E[Y;A]$.

| Cây nào? | Số giỏ | Thẻ 2, 5, 7 | Thẻ 4, 4, 4 | Thẻ 3, 3, 7 |
|---|---:|---:|---:|---:|
| tất cả | 80 | 80 | 80 | 80 |
| đất cát | 20 | 20 | 40 | 30 |
| đất sét | 25 | 25 | 20 | 15 |
| đất thịt | 35 | 35 | 20 | 35 |

Tính cả vườn thì ba tấm đều đúng, và tấm cuối còn đúng cả ở đất thịt. Đến đất cát thì hai tấm kia hỏng. Tấm của bà đan giỏ qua hết, kể cả bốn câu không có trong bảng, vì tổng của chúng là tổng của các dòng này.

Bản thân chữ nghĩa thì không quan trọng. Nếu bác làm vườn gọi đất của mình là "vàng", "đỏ" và "nâu" thì vẫn trả lời được đúng tám câu ấy, và các phỏng đoán vẫn thế. Nếu bác chỉ nói "cát" hay "không phải cát" thì còn bốn câu, và phỏng đoán tốt nhất là $2$ và $6$. Điều đáng kể là tập hợp những câu hỏi trả lời được. Ta gọi tập hợp ấy là **thông tin**.

## Có thể có hai quy tắc không?

Giả sử hai quy tắc $g$ và $h$ đều thỏa hai điều kiện. Hãy nhìn những trường hợp $g$ cao hơn $h$. Hai quy tắc chỉ dùng những gì nhìn thấy, nên "$g$ có cao hơn $h$ không?" là câu hỏi trả lời được. Theo điều kiện thứ hai, ở câu ấy cả hai có cùng một tổng, là tổng của $Y$. Thế nhưng trong mỗi trường hợp ấy $g$ lại là số lớn hơn.

![Hình 4. Hai quy tắc cho những sáng ô kính có nước. Trên đoạn tô màu, tổng của g phải lớn hơn, vậy mà hai tổng lại phải bằng nhau.](figs/04-vi.svg)

Hai điều đó chỉ đi được với nhau khi những trường hợp ấy có xác suất $0$. Ở chỗ $h$ cao hơn $g$ cũng thế. Vậy hai phỏng đoán tốt nhất bất kỳ trùng nhau với xác suất $1$, sách gọi là trùng nhau hầu chắc chắn. Không đòi hơn được nữa. Nếu hễ nước đứng ở đúng $80$ là Oliver ghi $3$ thay vì $80$ thì không tổng nào nhận ra.

Còn chuyện với mỗi loại thông tin đều có một quy tắc như thế thì ta công nhận. Chứng minh cần đến lý thuyết độ đo. Chỉ phải biết rằng trung bình của độ lớn $|Y|$ là hữu hạn.

## Con bọ rùa trên sợi dây

Chuyện gì có xác suất $0$ thì không làm tổng nào thay đổi. Nghe thì vô hại, vậy mà nó dẫn đến một cuộc cãi nhau. Bác làm vườn có một luống đất vuông cạnh một mét, và một sợi dây căng từ góc dưới bên trái sang góc đối diện. Một con bọ rùa đậu xuống luống, chỗ nào cũng có khả năng như nhau. "Nó đậu đúng trên sợi dây!", có tiếng gọi. Trung bình nó cách cạnh trái bao xa?

Oliver vạch quanh sợi dây một dải hẹp, chỗ nào cũng rộng như nhau, rồi thu nó hẹp dần. Trung bình vẫn ở $1/2$ mét. Alice quỳ ở góc luống và lấy mọi chỗ nằm gần đúng theo hướng sợi dây. Đó là một hình nêm. Cách góc xa gấp đôi thì nêm rộng gấp đôi. Các lát cắt của mái nhà trong câu chuyện thứ hai cũng cao dần lên như thế, và trung bình của chúng nằm ở hai phần ba. Nêm càng hẹp thì trung bình càng tiến về $2/3$ mét.

![Hình 5. Hai cách thu hẹp về cùng một sợi dây. Chấm đỏ chỉ khoảng cách trung bình tới cạnh trái.](figs/05-vi.svg)

Cả hai tính đều đúng. Oliver đo con bọ rùa lệch khỏi sợi dây bao nhiêu, Alice đo nó nằm theo hướng nào. Đó là hai loại thông tin, và loại nào cũng có phỏng đoán tốt nhất của mình. Còn riêng câu "nó ở trên sợi dây" có xác suất $0$, một mình nó chưa đủ để đoán. Phải nói rõ đã đo cái gì.

Bản tin thời tiết ngày nào cũng làm việc với những thông tin khác nhau. Có hai trạm cùng dự báo nhiệt độ ngày mai cho một thị trấn. Trạm trên núi thấy mây và báo thị trấn sẽ $14$ độ. Trạm bên biển thấy gió trên mặt nước và báo $17$ độ. Chưa chắc có trạm nào sai, vì mỗi trạm đưa ra trung bình ứng với những gì mình thấy. Muốn so hai trạm thì chọn một câu mà cả hai cùng trả lời được, như "Có phải tháng Sáu không?". Nếu cả hai dùng quy tắc tốt nhất của mình thì xét trên mọi ngày tháng Sáu, dự báo của hai bên có cùng một trung bình, và đó là trung bình của nhiệt độ thật ở thị trấn.

![Hình 6. Hai trạm và một thị trấn. Thông tin khác nhau, nên hai dự báo khác nhau vẫn có thể cùng là phỏng đoán tốt nhất.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ ô kính trống đến hai cách thu hẹp về một sợi dây.](figs/07-vi.svg)

::: {.verse}
**Ô kính khô**

| Mặt kính còn ngấn nước,
| Tôi đọc vạch mà ghi.
| Mặt kính khô, gỗ sẫm,
| Chẳng đọc được điều gì.
|
| Không thấy cũng là thấy:
| Nước ở nửa dưới thôi.
| Từ không lên năm chục,
| Ghi điểm giữa, xong rồi.
|
| Hỏi điều tôi đáp được,
| Rồi cộng nước từng ngày,
| Cộng những số tôi đoán,
| Hai tổng khớp, lạ thay.
:::

Sổ ghi kín trang thì trời đã sang thu, và bác làm vườn lấy các thẻ gỗ ra khỏi túi. Bà bếp chỉ lo một chuyện. Táo của những cây bốc được sẽ xếp lên cái kệ trong hầm của bà. "Chẳng ai biết một cây được bao nhiêu giỏ", bà nói, "cũng chẳng ai biết một giỏ nặng bao nhiêu. Thế kệ của tôi phải chắc đến mức nào?"

## Bí mật toán học

> **Thông tin.** Một tập hợp $\mathcal G$ các câu hỏi gọi là một $\sigma$-đại số nếu nó chứa câu lúc nào cũng trả lời "có", chứa $A$ thì cũng chứa "không phải $A$", và chứa $A_1,A_2,\dots$ thì cũng chứa "ít nhất một trong các câu ấy".
>
> **Kỳ vọng có điều kiện.** Giả sử $E|Y|<\infty$. Biến ngẫu nhiên $g$ gọi là $E[Y\mid\mathcal G]$ nếu
> 1. $g$ chỉ phụ thuộc vào $\mathcal G$: với mọi số $c$, câu hỏi "$g\le c$?" thuộc $\mathcal G$,
> 2. với mọi $A$ trong $\mathcal G$ ta có $E[g;A]=E[Y;A]$.
>
> Có một $g$ như thế, và hai $g$ bất kỳ trùng nhau với xác suất $1$.

Câu hỏi ở đây chính là biến cố của Chương 1. Chữ "đại số" ý nói có thể tính toán với các câu hỏi, bằng "không phải" và "ít nhất một trong các câu ấy". Chữ cái Hy Lạp $\sigma$, đọc là xích-ma, ý nói được làm thế với vô hạn câu cùng lúc. Điều kiện thứ nhất nghĩa là ai trả lời được các câu hỏi trong $\mathcal G$ thì cũng biết số $g$. Người ấy cứ hỏi "$g\le10$?", "$g\le20$?" và cứ thế, rồi khép dần lại quanh nó. Trong $E[Y;A]$, ta nhân $Y$ với $1$ nếu $A$ xảy ra, với $0$ nếu không, rồi lấy trung bình. Nếu $\mathcal G$ gồm mọi câu hỏi mà biết $X$ là trả lời được thì ta viết $E[Y\mid X]$ như trước. Với một bảng, điều kiện thứ hai cho ra trung bình của từng dòng, vì câu "$X=x$?" có xác suất lớn hơn $0$ và chia cho nó được. Quy tắc tháp cũng nằm sẵn trong điều kiện thứ hai: cứ lấy câu hỏi lúc nào cũng trả lời "có".

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ô kính trống | Trong sổ ghi 25 chứ không phải 50 | Không thấy gì cũng có thể là thông tin |
| $E[Y;A]$ | Chỉ tính những sáng trả lời "có" | So sánh mà không cần chia |
| Hai điều kiện | Có quyền ghi, và tổng nào cũng đúng | Nhận ra phỏng đoán tốt nhất, dù tìm bằng cách nào |
| Thông tin | Tám câu hỏi, hoặc bốn | Điều đáng kể là trả lời được những gì |
| Trùng nhau với xác suất $1$ | Một số ghi sai ở đúng mức 80 | Phỏng đoán tốt nhất được xác định đến đâu |
| Sợi dây | Một dải và một hình nêm | Phải nói rõ đã đo cái gì |

## Thử nghĩ xem

1. Một cái thùng khác có ô kính ở nửa dưới. Đọc được mực nước cho đến $50$, còn cao hơn thì chỉ thấy cả ô kính ngập nước. Khi ấy phải ghi số nào vào sổ? Hãy thử lại bằng câu hỏi "Ô kính có ngập hết không?".
2. Có người gieo một con xúc xắc cân đối và chỉ cho bạn biết mặt ra là $1$ hoặc $2$, là $3$ hoặc $4$, hay là $5$ hoặc $6$. Bạn trả lời được bao nhiêu câu hỏi, và phỏng đoán tốt nhất cho con số là gì?
3. Oliver đề nghị cho vườn táo tấm thẻ $1$, $6$, $8$. Những tổng nào khớp với số giỏ, những tổng nào không?

::: {.answers}
**Lời giải.** 1. Còn lại những buổi sáng từ $50$ đến $100$, trung bình là $75$. Với câu hỏi ấy, nước cho $\tfrac12\cdot75=37{,}5$, sổ cũng vậy. 2. Có $2\cdot2\cdot2=8$ câu hỏi. Các phỏng đoán tốt nhất là $1{,}5$, $3{,}5$ và $5{,}5$. 3. Tất cả các cây: $10+30+40=80$, đúng. Đất cát: $10$ thay vì $20$. Đất sét: $30$ thay vì $25$. Đất thịt: $40$ thay vì $35$. Trong tám câu, chỉ câu lúc nào cũng "có" và câu lúc nào cũng "không" là khớp.
:::

## Ghi chú lịch sử

**Một điểm trên mặt cầu.** Émile Borel kể một câu đố giống như chuyện con bọ rùa. Người ta bốc một điểm trên mặt cầu, miền nào có xác suất theo diện tích của miền ấy. Rồi có tin rằng điểm nằm trên một đường tròn lớn nào đó. Mọi chỗ trên đường tròn ấy có khả năng như nhau không? Nếu thu hẹp về đường tròn bằng một vành đai rộng đều thì có. Nếu lấy những múi mỏng giữa hai kinh tuyến, như múi cam, thì điểm nằm gần xích đạo nhiều hơn gần hai cực. Năm 1933, trong cuốn sách về nền tảng của xác suất, Andrei Kolmogorov viết rằng không được nói đến xác suất có điều kiện đối với một điều kiện riêng lẻ có xác suất $0$. Định nghĩa của chính ông thì so các tổng, như cuốn sổ của ta.

*Nguồn: A. N. Kolmogorov, Foundations of the Theory of Probability, bản tiếng Anh lần thứ hai, Chelsea 1956, chương V, mục 2 và 4.*
