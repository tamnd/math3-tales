---
title: Cái túi đựng bốn mươi con số
form: 2
quote: "Bản đồ đúng gần hết mọi chỗ, và người tôi cũng khô gần hết mọi chỗ."
by: "Giáo sư Abel, mặc quần đi mượn"
---

Thung lũng Ngăn Nắp do một ông thợ vườn xếp đặt, và ông này không chịu nổi con số nào chỉ xuất hiện có một lần.

Ông chia thung lũng thành tám hàng, mỗi hàng tám thửa ruộng, rồi đắp hoặc đào cho độ cao mỗi thửa chẵn mét, tính từ sàn hầm nhà máy xay. Khi ông làm xong, độ cao nào đã có mặt thì có mặt đúng tám lần, và nghe nói lúc nhắm mắt ông mãn nguyện lắm. Ông chỉ quên mỗi nước. Mặt nước cao hơn sàn hầm $8$ mét, thửa nào thấp hơn thế thì nước tràn vào. Cho nên thung lũng Ngăn Nắp có tám cái ao, cái nào cũng sâu một mét.

![Hình 1. Độ cao của thung lũng Ngăn Nắp, tính bằng mét. Các thửa màu xanh cao 7 mét và nằm dưới nước.](figs/01-vi.svg)

Giáo sư Abel được mời đến đó nói chuyện. Ông có bản đồ thung lũng, nằm trong một tập bản đồ mà phải hai người khiêng, với điều kiện hai người ấy đang không giận nhau. Nhưng lên tàu thì mỗi khách chỉ được mang một cái túi nhỏ. Xếp đôi dép đi trong nhà vào, xếp bánh mì vào, thì còn chỗ cho đúng $40$ con số. Bản đồ có $64$ số.

## Ba cách xếp túi

Oliver xếp năm hàng phía trên, vì ở đó có tiệm bánh mì, có một người bạn và một cái xích đu. Ba hàng dưới cậu bỏ trống.

"Thế những người ở dưới ấy thì sao?" cô bé Alice hỏi.

"Dưới ấy có xích đu đâu," Oliver đáp.

Alice thì xếp bốn mươi độ cao lớn nhất, vì cô cho rằng số lớn mới là số quan trọng. Nhưng biết một độ cao mà không biết ở thửa nào thì cũng như chưa biết. Ghi thêm số hàng và số cột thì mỗi độ cao chiếm ba chỗ, và mới được mười ba thửa là túi đã đầy. Mọi người tế nhị làm như không nhận ra.

Giáo sư Abel không chọn thửa ruộng nào cả. Ông giơ bản đồ ra xa hết tầm tay, bỏ kính, rồi nhìn cho đến khi mọi thứ nhòe đi vừa đủ. Lúc này chỉ còn bốn khối lớn: cao, thấp, thấp, cao. Ông ghi lại điều ấy bằng $34$ con số, trong túi còn thừa sáu chỗ.

"Bốn khối thì bốn số là đủ chứ ạ," Oliver nói.

"Đủ, nếu đã có người xếp thung lũng thành khối sẵn cho cậu, và ai cũng biết thế," giáo sư đáp. Cách của ông thì không cần ai xếp sẵn. Bảng số nào cũng dùng được, nên tốn hơn một chút.

Muốn so ba cái túi, ta xem ở từng thửa bản đồ mang theo lệch độ cao thật bao nhiêu, thửa bỏ trống thì tính là $0$. Bình phương mọi độ lệch, lấy trung bình, rồi lấy căn. Đây chính là cách đo của giáo sư ở hội chợ, đem chia đều cho các thửa. Ta gọi kết quả là độ lệch điển hình.

| Ai xếp | Trong túi có gì | Bao nhiêu số | Độ lệch điển hình |
|---|---|---|---|
| Oliver | năm hàng | 40 | 13,98 m |
| Alice | bốn mươi số lớn nhất | 40, chưa kể vị trí | 5,60 m |
| Giáo sư Abel | bản đồ nhòe | 34 | 4,58 m |

![Hình 2. Ba tấm bản đồ đã xếp vào túi. Thửa có gạch chéo là thửa bỏ trống.](figs/02-vi.svg)

## Mỗi mảnh trải khắp thung lũng

Một tấm bản đồ nhòe bất kỳ thì ghi lại bằng cách nào? Không phải bằng cách chọn thửa này bỏ thửa kia. Ta tách thung lũng thành nhiều mảnh chồng lên nhau, mảnh nào cũng trải khắp thung lũng, giống như hôm nọ ta tách một cỗ máy thành các nhạc công.

Một mảnh gồm một dải tám số dọc mép trái, một dải tám số dọc mép trên và một trọng số. Độ cao ở một thửa bằng trọng số nhân với số ở bên trái rồi nhân với số ở phía trên. Trong mảnh thứ nhất, mọi số trên hai dải đều là $1$ và trọng số là $20$. Nghĩa là cả thung lũng cao $20$ mét. Làm bản đồ thì như thế hơi sơ sài, nhưng được cái không thiên vị ai.

Mảnh thứ hai có trọng số $10$, mỗi dải gồm bốn số $1$ rồi đến bốn số $-1$. Thửa nào có hai dấu giống nhau thì được cộng $10$ mét, thửa nào có hai dấu khác nhau thì bị trừ $10$ mét. Chồng hai mảnh lên nhau ta được bốn khối, $30$ và $10$, $10$ và $30$.

![Hình 3. Mảnh thứ hai. Ở mỗi thửa, lấy 10 nhân với số bên trái rồi nhân với số phía trên.](figs/03-vi.svg)

Hai dải số ấy không phải do giáo sư nghĩ ra. Một bảng độ cao cũng có thể xem là một cỗ máy, nhận vào tám số và trả ra tám số. Vì thế bảng cũng có hai chữ thập, và các dải chính là các cánh của hai chữ thập ấy. Thử bằng tích vô hướng như ở chương 10: vuông góc thì phải ra $0$. Dải thứ nhất với dải thứ hai cho bốn số $1$ và bốn số $-1$, cộng lại bằng $0$. Lấy hai dải nào khác trong năm mảnh, cộng và trừ cũng bù nhau như thế.

Một cánh dài $1$, còn dải gồm tám số $1$ hoặc $-1$ thì dài $\sqrt8$. Rút cả hai dải của một mảnh về độ dài $1$ nghĩa là hai lần chia cho $\sqrt8$. Muốn độ cao vẫn như cũ thì trọng số phải lớn gấp $\sqrt8\cdot\sqrt8=8$, và khi đó trọng số chính là giá trị kỳ dị.

| Mảnh | Trọng số trên bản đồ | Giá trị kỳ dị | Thêm vào mỗi thửa |
|---|---|---|---|
| 1 | 20 | 160 | 20 ở khắp nơi |
| 2 | 10 | 80 | 10 hoặc −10 |
| 3 | 4 | 32 | 4 hoặc −4 |
| 4 | 2 | 16 | 2 hoặc −2 |
| 5 | 1 | 8 | 1 hoặc −1 |

Các mảnh được xếp theo trọng số, lớn trước, nhỏ sau. Chồng đủ năm mảnh thì thửa nào cũng đúng đến từng mét, kể cả ao. Dừng sớm hơn thì được một tấm bản đồ thô hơn. Bản đồ gồm $k$ mảnh đầu tiên được ký hiệu là $A_k$.

![Hình 4. Thung lũng sau một, hai, ba, bốn và năm mảnh.](figs/04-vi.svg)

Mỗi mảnh tốn $8+8+1=17$ con số, dù trên đó ghi gì.

| Số mảnh | Bao nhiêu số | Thửa lệch nhiều nhất | Độ lệch điển hình |
|---|---|---|---|
| 1 | 17 | 17 m | 11 m |
| 2 | 34 | 7 m | 4,58 m |
| 3 | 51 | 3 m | 2,24 m |
| 4 | 68 | 1 m | 1 m |
| 5 | 85 | 0 | 0 |

Túi chứa được hai mảnh. Bốn mảnh thì đã tốn hơn cả $64$ độ cao ban đầu, nên cách này chỉ có lợi khi ta cần ít mảnh. Bảng càng lớn thì càng có lợi. Với một nghìn hàng và một nghìn cột, một mảnh tốn $2001$ số, còn cả bảng là một triệu số.

## Chưa nhìn đã biết lệch bao nhiêu

Để tính độ lệch điển hình, ta đã đi qua đủ $64$ thửa. Thật ra không cần. Những gì thiếu trên tấm bản đồ nhỏ chính là những gì để lại ở nhà: mảnh thứ ba, thứ tư và thứ năm. Ba mảnh ấy gộp lại cũng là một bảng số, mà chữ thập và lực kéo của bảng ấy thì ta đã biết sẵn: $32$, $16$ và $8$.

Vậy cứ thế mà đọc ra hai số đo đã gặp ở hội chợ. Chuẩn toán tử của sai số là lực kéo lớn nhất còn sót lại, tức là $32$, và đó chỉ đơn giản là giá trị kỳ dị kế tiếp. Không thửa nào lệch quá con số này, và ở đây thửa lệch nhiều nhất chỉ lệch $7$. Chuẩn Frobenius là căn của tổng các bình phương:

$$\sqrt{32^2+16^2+8^2}=\sqrt{1344}\approx36{,}66$$

Đem chia đều cho $64$ thửa, nghĩa là chia cho căn của $64$, ta lại được $4{,}58$. Cũng có thể hỏi phần mang theo được là bao nhiêu. Bình phương cả năm giá trị kỳ dị rồi cộng lại được $33\,344$, riêng hai số đầu được $32\,000$. Vậy là $96$ phần trăm.

![Hình 5. Năm giá trị kỳ dị. Các thanh màu cam nằm trong túi, các thanh màu xám là sai số.](figs/05-vi.svg)

## Có ai xếp khéo hơn được không?

Oliver tin chắc rằng người nào thật khéo sẽ tìm được hai dải tốt hơn cho mép trái và hai dải tốt hơn cho mép trên. Cậu tìm đến lúc cơm tối nguội ngắt. Không thể tìm được đâu, và có thể hiểu vì sao.

Hãy bắt đầu với bản đồ chỉ có một mảnh, dải số thì ai muốn chọn thế nào cũng được. Xem như một cỗ máy, tấm bản đồ này là một ban nhạc chỉ có một nhạc công, như ở truyện 13.3, và ông ấy có một cái tai. Mũi tên nào đi vào, ông cũng chỉ đo đúng một số, là mũi tên ấy đi được bao xa dọc theo dải trên, rồi mọi thứ khác đều tính từ số ấy. Bây giờ lấy hai cánh mạnh nhất của thung lũng thật, hai cánh được kéo giãn gấp $160$ và gấp $80$, rồi xét mọi mũi tên nằm trên mặt phẳng chứa hai cánh ấy. Mặt phẳng có hai chiều, một cái tai nghe không xuể. Thế nào trên đó cũng có một mũi tên mà cái tai nghe ra số $0$, và bản đồ trả lời $0$. Lấy mũi tên ấy dài $1$. Thung lũng thật kéo giãn mọi mũi tên trên mặt phẳng ấy ít nhất là gấp $80$, vì $80$ là lực kéo của cánh yếu hơn. Vậy thung lũng trả ra một mũi tên dài từ $80$ trở lên, còn bản đồ trả ra $0$, nên sai số của bản đồ có chuẩn toán tử ít nhất là $80$.

![Hình 6. Dù chọn dải số nào, bản đồ một mảnh cũng trả lời 0 trên một đường nét đứt. Còn thung lũng kéo giãn mũi tên trên đường ấy ít nhất là gấp 80.](figs/06-vi.svg)

Có hai mảnh thì có hai cái tai, ta lấy ba cánh mạnh nhất. Ba chiều mà chỉ có hai tai thì vẫn không nghe xuể. Lại có một mũi tên được trả lời là $0$, trong khi thung lũng kéo giãn ít nhất là gấp $32$. Vậy không bản đồ hai mảnh nào có sai số nhỏ hơn $32$, mà sai số ở bản đồ của giáo sư đúng bằng $32$.

Đo theo cách kia, bằng tổng các bình phương, bản đồ này cũng thắng mọi bản đồ có nhiều nhất hai mảnh. Muốn chứng minh điều đó thì cần một lập luận khác, dài hơn, và truyện này không kể. Cũng nên để ý ai được dự cuộc thi: những bản đồ ghép từ nhiều nhất hai mảnh. Còn ai xếp bốn mươi con số theo một lối hoàn toàn khác thì phép chứng minh không nói gì về người ấy.

## Trước khi xếp túi

Cái túi nhỏ có đủ hay không, cứ nhìn bộ giá trị kỳ dị là biết. Ở bảng dưới, lần nào ta cũng giữ hai mảnh.

| Các giá trị kỳ dị | Mang theo được | Nghĩa là gì |
|---|---|---|
| 160; 80; 32; 16; 8 | 96% | Giảm nhanh, túi nhỏ là đủ |
| 100; 90; 80; 70; 60 | 55% | Giảm chậm, gần một nửa bị thiếu |
| 70; 70; 70; 70; 70 | 40% | Mảnh nào cũng đáng giá như nhau |

![Hình 7. Ba bộ giá trị kỳ dị. Màu cam là hai mảnh được giữ lại.](figs/07-vi.svg)

Ở bộ cuối, đến một cách chọn tốt nhất duy nhất cũng không có. Nếu mảnh cuối giữ lại và mảnh đầu bỏ đi mà nặng bằng nhau thì đổi chỗ chúng cho nhau, sai số vẫn thế. Người khác sẽ mang theo một tấm bản đồ khác, tốt đúng bằng tấm của bạn.

## Giáo sư đi dạo

Ông lên đường với hai mảnh, sáu chỗ trống thì nhét một quả lê. Tàu chạy đúng giờ. Chín rưỡi tối, một tay cầm bản đồ, một tay xách đèn, ông đi dọc hàng ruộng thứ nhất, từ trái sang phải. Ở bốn thửa cuối, bản đồ ghi $10$, mà mặt nước ở mức $8$. Vậy là cao hơn nước những hai mét, nên ông không nhìn xuống chân.

Độ cao thật ở đó là $9$, $7$, $11$ và $13$.

![Hình 8. Bốn thửa cuối của hàng thứ nhất. Đường nét đứt là bản đồ mang theo.](figs/08-vi.svg)

::: {.verse}
**Trong túi có gì**

| Bản đồ ghi chỗ này khô,
| Giáo sư cất bước, chẳng dò nông sâu.
| Đồi cao, bãi thấp thuộc làu,
| Cái ao bỏ lại phía sau, ở nhà.
| Nhởn nhơ thêm một bước xa:
| Ùm! Ông đứng giữa ao nhà người ta.
:::

Ở thửa ấy bản đồ sai $3$ mét. Như thế còn ít hơn độ lệch điển hình, và chẳng ai thất hứa. Nhưng tổng các bình phương chỉ biết đếm mét, còn nước là gì thì con số ấy chưa nghe nói bao giờ. Với tấm bản đồ, lệch $3$ mét ở đâu cũng như nhau. Với giáo sư, có một chỗ lệch $3$ mét, và chỗ ấy ngập đến hông.

Cho nên mảnh nhỏ chưa chắc đã là mảnh không quan trọng. Muốn biết đồi nằm ở đâu thì hai mảnh là đủ. Muốn đi đêm thì hãy mang thêm danh sách các ao. Khi chưa biết tấm bản đồ dùng vào việc gì, không ai nói được mảnh nào có thể để ở nhà.

Giáo sư vẫn nói chuyện đúng hẹn, trong một chiếc quần đi mượn. Đề tài là sự chính xác.

## Con đường đã đi

![Hình 9. Cách xếp một cái túi nhỏ.](figs/09-vi.svg)

Chủ nhật, cái túi mở miệng nằm phơi, và mèo Euclid nằm trong túi. Mèo vừa khít cái túi, dù chẳng ai đem mèo lên cân.

Alice ghi vào sổ điều cô muốn biết từ hôm trước. Tùy ta hỏi gì mà bỏ nhiều hay bỏ ít, và chưa xếp túi đã đọc được sai số từ những giá trị kỳ dị để ở nhà. Số đầu tiên trong đó là lực kéo lớn nhất của sai số, còn căn của tổng các bình phương là số đo của giáo sư. Nhưng cô chưa tin hẳn cái thung lũng này. Một ông thợ vườn đã xếp mọi thứ ngay ngắn, nên năm mảnh là đủ cho tất cả. Ngoài đời thì chẳng ai xếp sẵn các con số cho ta. Với một bức ảnh thật, cách này có dùng được không?

## Bí mật toán học

> Cho $A$ có $m$ hàng, $n$ cột và các giá trị kỳ dị $\sigma_1\ge\sigma_2\ge\dots\ge\sigma_r>0$. Với $k<r$, lấy $k$ mảnh đầu tiên:
>
> $$A_k=\sigma_1\mathbf u_1\mathbf v_1^{\mathsf T}+\dots+\sigma_k\mathbf u_k\mathbf v_k^{\mathsf T}$$
>
> **Định lý Eckart và Young:** với mọi ma trận $B$ cùng cỡ có hạng không quá $k$,
>
> $$\begin{aligned}\lVert A-B\rVert&\ge\lVert A-A_k\rVert=\sigma_{k+1},\\ \lVert A-B\rVert_F&\ge\lVert A-A_k\rVert_F=\sqrt{\sigma_{k+1}^2+\dots+\sigma_r^2}\end{aligned}$$
>
> **Chi phí** cho $A_k$: $k(m+n+1)$ số thay cho $mn$ số.
>
> **Nếu $\sigma_k=\sigma_{k+1}$** thì có hơn một ma trận $B$ tốt nhất.

Ở đây $B$ là một tấm bản đồ bất kỳ có nhiều nhất $k$ mảnh, và $A-B$ là bảng các độ lệch. Hai vạch đứng không kèm chữ là chuẩn toán tử, tức lực kéo lớn nhất. Hai vạch đứng kèm chữ $F$ nhỏ là chuẩn Frobenius. Chữ $\mathbf u$ chỉ dải bên trái đã rút về độ dài $1$, còn $\mathbf v^{\mathsf T}$ chỉ dải phía trên.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Một mảnh | Một dải bên trái, một dải phía trên, một trọng số | Nói về cả bảng bằng ít con số |
| Bản đồ $A_k$ | Thung lũng thành bốn khối | Giữ nét lớn, bỏ nét nhỏ |
| Chi phí | Mỗi mảnh 17 con số | Biết khi nào không có lợi |
| Sai số | Các thanh màu xám để ở nhà | Chưa nhìn đã biết sai bao nhiêu |
| Tốt nhất | Một cái tai không nghe xuể hai chiều | Thôi đi tìm dải số tốt hơn |
| Giới hạn | Cái ao ở độ cao 7 mét | Hỏi xem bản đồ dùng để làm gì |

## Thử nghĩ xem

1. Một bảng số có các giá trị kỳ dị $10$, $3$, $1$ và $0{,}5$. Bạn giữ hai mảnh. Sai số theo chuẩn toán tử là bao nhiêu, theo chuẩn Frobenius là bao nhiêu?
2. Một bảng có $200$ hàng và $300$ cột. Mười mảnh tốn bao nhiêu số? Từ bao nhiêu mảnh trở đi thì hết có lợi?
3. Thay cỗ máy $\begin{pmatrix}5&0\\0&5\end{pmatrix}$ bằng một mảnh duy nhất. Hãy nêu một mảnh tốt nhất và cho biết sai số. Có phải chỉ có một mảnh như vậy không?

::: {.answers}
**Lời giải.** 1. Theo chuẩn toán tử là $1$, giá trị kỳ dị kế tiếp. Theo chuẩn Frobenius là $\sqrt{1+0{,}25}\approx1{,}118$. 2. Một mảnh tốn $200+300+1=501$ số, mười mảnh tốn $5010$ số thay cho $60\,000$ số. Với $119$ mảnh thì vẫn dưới $60\,000$, với $120$ mảnh thì đã vượt. 3. Mảnh $\begin{pmatrix}5&0\\0&0\end{pmatrix}$ có sai số $5$. Không thể tốt hơn, vì giá trị kỳ dị kế tiếp là $5$. Mảnh $\begin{pmatrix}0&0\\0&5\end{pmatrix}$ cũng tốt y như thế, nên không phải chỉ có một.
:::

## Ghi chú lịch sử

**Một định lý sinh ra từ ngành tâm lý.** Tháng 9 năm 1936, Carl Eckart và Gale Young công bố một bài báo dài tám trang trong tập đầu tiên của *Psychometrika*, tạp chí về đo lường trong tâm lý học. Tên bài nói đúng điều mà truyện này kể: "Xấp xỉ một ma trận bằng một ma trận khác có hạng thấp hơn". Ma trận họ nghĩ đến là một bảng điểm. Trong phần tóm tắt, họ viết rằng bài toán luôn có lời giải, và lời giải ấy "thường là duy nhất". Chữ "thường" để dành cho trường hợp ta vừa gặp với năm trọng số bằng nhau, khi đổi mảnh này lấy mảnh kia mà không ai nhận ra.

*Nguồn: C. Eckart và G. Young, "The Approximation of One Matrix by Another of Lower Rank", Psychometrika 1, 1936, trang 211 đến 218, trang đầu và phần tóm tắt.*

**Tìm ra trước khi được tìm ra.** Định lý mang tên Eckart và Young, nhưng G. W. Stewart cho rằng gọi như thế là không đúng. Erhard Schmidt đã chứng minh định lý này từ năm 1907, trong một công trình về phương trình tích phân. Ở đó, thay cho bảng số là một hàm hai biến, có thể ví như một thung lũng có vô số thửa ruộng, và Schmidt hỏi rằng chỉ với vài mảnh thì ghép lại được giống đến đâu. Eckart và Young tìm lại kết quả ấy cho các bảng số. Năm 1960, Leon Mirsky chỉ ra rằng vẫn ma trận $A_k$ ấy thắng theo mọi cách đo mà phép xoay không làm thay đổi, tức là thắng cả theo chuẩn hạt nhân của vị giám khảo thứ ba ở hội chợ.

*Nguồn: G. W. Stewart, "On the Early History of the Singular Value Decomposition", SIAM Review 35, 1993, trang 551 đến 566.*
