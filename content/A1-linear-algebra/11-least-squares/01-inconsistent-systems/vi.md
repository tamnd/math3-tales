---
title: Những nhân chứng không đồng ý với nhau
form: 2
quote: "Cả ba nhân chứng đều thề nói đúng sự thật, và sự thật là 10, 12 và 11 xen-ti-mét."
by: "Oliver, làm luật sư đến sáu giờ chiều"
---

Bác Henry có một chiếc thước, mượn thêm hai chiếc nữa, và từ bữa sáng đến giờ bác giận cả ba. Đã ba mươi năm nay, bác ngắm sao trong đài thiên văn nhỏ trên ngọn đồi phía bắc, giữa những chiếc kính thiên văn bằng đồng và những tấm bản đồ sao ố vàng như phô mai để lâu. Chiếc lớn nhất có một thanh đồng ngắn chống dưới bụng. Chống mãi ba mươi năm, thanh đồng đã bắt đầu cong. Bác thợ rèn dưới thung lũng nhận làm thanh mới, chỉ cần cho biết chiều dài, và đúng sáu giờ chiều thì tắt lò.

Không ai mang thanh đồng xuống cho bác thợ rèn được, vì cả chiếc kính thiên văn đang tựa lên đó. Thế là bác Henry cầm nến chui xuống dưới kính thiên văn, đo ba lần bằng ba chiếc thước.

| Thước | Đo được |
|---|---:|
| Của bác Henry | 10 cm |
| Của ông William, vẫn để trên bàn thợ mộc | 12 cm |
| Của cô Eleanor, có vẽ hoa hồng | 11 cm |

"Vậy là có hai chiếc nói dối," Oliver bảo.

"Có khi cả ba đều sai," bác Henry đáp. "Nhưng bác chỉ được gửi cho thợ rèn một con số thôi. Gửi số nào bây giờ?"

![Hình 1. Một thanh đồng và ba chiếc thước. Đầu thanh đồng rơi vào ba vạch khác nhau.](figs/01-vi.svg)

## Phiên tòa

Gặp nhân chứng khai mỗi người một phách thì phải mở tòa, Oliver biết rõ như thế. Cậu đặt ba chiếc thước lên ba chiếc ghế, mời mèo Euclid làm quan tòa, còn mình làm luật sư, rồi yêu cầu từng chiếc khai lại thật chậm xem thanh đồng dài bao nhiêu. Chiếc nào cũng khai y như cũ. Cả đời một chiếc thước chỉ có một ý kiến, và ý kiến ấy đã in sẵn trên mình.

::: {.verse}
**Phiên tòa ba chiếc thước**

| Ba thước ngồi ba ghế,
| Quan tòa ngủ say sưa.
| Luật sư ho một tiếng:
| "Ai nói thật, xin thưa!"
|
| "Mười!" Thước đầu dõng dạc.
| "Mười hai!" Thước hai xen.
| Thước ba thưa: "Mười một,
| Đo kỹ dưới ánh đèn."
|
| "Vậy ai là kẻ dối?"
| "Thưa, nào có ai gian.
| Mỗi người sai một chút,
| Đuổi ai cũng là oan.
|
| Xin tòa nghe cho hết,
| Ghi đủ cả ba phần.
| Sự thật không ngồi ghế,
| Nhưng chắc ở rất gần."
:::

Tay hơi run, ngọn nến lập lòe, vạch số 0 của chiếc thước cũ đã mòn: đo thật thà đến mấy vẫn thường sai một chút. Vậy mà gộp lại, ba nhân chứng đã cho ta một tin có ích. Thanh đồng dài chừng mười một xen-ti-mét, và chắc chắn không phải năm mươi.

Gọi $x$ là chiều dài thanh đồng. Mỗi chiếc thước cho một phương trình:

$$x=10,\qquad x=12,\qquad x=11$$

Ba phương trình mà chỉ có một ẩn, và không số nào thỏa mãn được cả ba. Một hệ như thế gọi là **hệ vô nghiệm**. Khi số phương trình nhiều hơn số ẩn, đây là chuyện thường gặp, vì lần đo nào cũng góp thêm một sai số nhỏ của riêng mình. Bỏ cả hệ đi thì bác thợ rèn không có số nào. Giữ một chiếc thước, bỏ hai chiếc, thì mất gần hết những điều đã biết. Vậy ta giữ cả ba, chỉ thôi mong làm vừa lòng cả ba một cách trọn vẹn. Ta đi tìm câu trả lời ít lệch với cả ba nhất. Cách làm ấy tên là **bình phương tối thiểu**. Vì sao có tên như vậy thì tan phiên tòa sẽ rõ.

## Những điều một con số có thể nói

Cô bé Alice nãy giờ ngồi nghe trên bậu cửa sổ. Ai có tội cô không cần biết, cô chỉ muốn biết ba chiếc thước đã nói gì. Cô viết ba phương trình chồng lên nhau:

$$\begin{pmatrix}1\\1\\1\end{pmatrix}x=\begin{pmatrix}10\\12\\11\end{pmatrix}$$

Đây là dạng $A\mathbf x=\mathbf b$ đã gặp ở chương 3: mỗi hàng của $A$ nhân với ẩn, và phải ra một số của $\mathbf b$. Ma trận $A$ chỉ có một cột toàn số $1$, vì mỗi chiếc thước đo thanh đồng đúng một lần. Vector $\mathbf b$ là những gì ta nghe được.

Giả sử thanh đồng dài đúng $x$. Khi ấy ba chiếc thước hoàn hảo sẽ khai $(x;x;x)$. Đoán $10$ thì ba thước phải khai $(10;10;10)$, đoán $12$ thì phải khai $(12;12;12)$, và đoán số nào thì ba thước cũng không thể khai $(10;12;11)$. Bây giờ, hãy vẽ ba số đo theo ba hướng trong không gian: số của thước Henry đo theo hướng ra trước, số của thước William sang phải, số của thước Eleanor lên trên. Đoán số nào thì điểm ứng với số ấy cũng nằm trên cùng một đường thẳng. Đường thẳng ấy là **không gian cột** của $A$, gồm mọi điểm mà $A\mathbf x$ tới được. Điểm $\mathbf b$ nằm chệch ra ngoài. Hệ vô nghiệm, vẽ ra, trông như thế.

![Hình 2. Đường thẳng chứa mọi điều mà một con số có thể nói. Điều ta nghe được không nằm trên đó. Các số ở bên phải là khoảng cách từ điều nghe được tới ba điểm của đường thẳng.](figs/02-vi.svg)

Ta không dời $\mathbf b$ được, vì đo thì đã đo rồi. Nhưng ta có thể đi dọc đường thẳng, tìm chỗ gần $\mathbf b$ nhất.

## Đừng cộng thẳng những chỗ lệch

Với mỗi câu trả lời, lấy số đo được trừ đi số mà câu trả lời ấy đoán. Phần còn lại gọi là **phần dư**:

$$\mathbf r=\mathbf b-A\mathbf x$$

Alice thử với ba con số đang có.

| Câu trả lời | Phần dư | Tổng | Tổng các bình phương |
|---:|---:|---:|---:|
| 10 | 0; 2; 1 | 3 | 5 |
| 11 | −1; 1; 0 | 0 | 2 |
| 12 | −2; 0; −1 | −3 | 5 |

Oliver liếc cột thứ ba rồi tuyên bố bế mạc. Số $11$ có tổng bằng $0$, mà đã lệch bằng $0$ thì còn ai lệch ít hơn được nữa. Nhưng thử mời ba chiếc thước điên, khai $1$, $21$ và $11$. Đoán $11$ thì phần dư là $-10$, $10$ và $0$, tổng cũng bằng $0$. Chiếc khai thiếu che cho chiếc khai thừa, và cái tổng chẳng nhìn thấy chiếc nào.

Bình phương thì không bao giờ âm, nên không thể che cho nhau. Trong Hình 3, mỗi chỗ lệch là cạnh của một tờ giấy vuông. Câu trả lời tốt nhất là câu trả lời tốn ít giấy nhất.

![Hình 3. Chỗ lệch của ba câu trả lời, vẽ thành hình vuông. Số 11 tốn ít diện tích nhất.](figs/03-vi.svg)

Dùng bình phương còn một lý do nữa, nằm ngay trong Hình 2. Theo định lý Pythagoras, tổng $r_1^2+r_2^2+r_3^2$ là bình phương độ dài của mũi tên $\mathbf r$. Độ dài ấy chính là khoảng cách từ chỗ đứng của câu trả lời trên đường thẳng tới $\mathbf b$. Làm cho tổng các bình phương nhỏ nhất và đi tới điểm gần nhất là cùng một việc.

## Vì sao trung bình thắng kiện

Còn $10{,}9$ thì sao, hay $11{,}2$? Chẳng ai muốn thử hết mọi số từ $10$ đến $12$. Alice viết tổng diện tích cho một câu trả lời $x$ bất kỳ rồi khai triển ra, được $3x^2-66x+365$. Mà $3(x-11)^2$ là $3x^2-66x+363$, chỉ kém đúng $2$, cho nên

$$(x-10)^2+(x-12)^2+(x-11)^2=3(x-11)^2+2$$

Số $2$ ở cuối lúc nào cũng còn đó, dù ta chọn $x$ thế nào. Phần đứng trước nó không bao giờ âm, và chỉ bằng $0$ khi $x=11$. Vậy $11$ là câu trả lời tốt nhất, và chỉ có một mình nó.

![Hình 4. Tổng diện tích ứng với mỗi câu trả lời. Đường cong có đúng một chỗ thấp nhất, tại 11. Nó không chạm tới 0, vì các nhân chứng không đồng ý với nhau.](figs/04-vi.svg)

Câu trả lời tốt nhất có tên là **nghiệm bình phương tối thiểu**. Nó được đội một chiếc mũ nhỏ, $\hat x=11$, để không ai nhầm nó với chiều dài thật. Mà con số này ta quen từ lâu: $(10+12+11)/3=11$, chính là trung bình cộng. Thay ba số khác, hay ba mươi số, thì chỉ có các số trong ngoặc thay đổi: chỗ thấp nhất bao giờ cũng là tổng chia cho số lần đo. Hóa ra cái trung bình mà ai cũng lấy theo thói quen lại chính là con số có tổng các bình phương nhỏ nhất.

## Một điểm gần nhất, nhiều lối đi tới

Trên một đường thẳng bao giờ cũng có đúng một điểm gần $\mathbf b$ nhất. Trên một mặt phẳng cũng vậy. Điểm gần nhất $A\hat{\mathbf x}$ ấy là những gì câu trả lời tốt nhất nói với từng nhân chứng, ở đây là $(11;11;11)$, và được gọi là **giá trị khớp**. Giá trị khớp lúc nào cũng có, và chỉ có một. Nếu các nhân chứng đồng ý với nhau thì khoảng cách bằng $0$, và bình phương tối thiểu cho lại đúng nghiệm bình thường.

Thế nhưng hai câu trả lời khác nhau có thể dẫn tới cùng một điểm. Giả sử đầu thanh đồng có đội một cái mũ đồng, và cả ba thước chỉ đo được thanh lẫn mũ. Bây giờ có hai ẩn: $x+y=10$, $x+y=12$ và $x+y=11$. Tổng tốt nhất vẫn là $11$. Có thể thanh dài $10$ và mũ dài $1$, cũng có thể thanh dài $7$ và mũ dài $4$, ba chiếc thước không cho biết gì thêm. Có ai đo riêng cái mũ đâu.

![Hình 5. Ba câu trả lời có cùng tổng 11. Ba chiếc thước thấy chúng tốt như nhau.](figs/05-vi.svg)

## Nhân chứng sau bếp lò

Oliver lại dẫn vào chiếc thước thứ tư, cậu mới tìm được phía sau bếp lò. Nó khai $110$. Trung bình của bốn số vọt lên $35{,}75$, một con số mà chẳng chiếc thước nào nói tới.

Đã bình phương thì kẻ đứng xa nhất lấn át hết, vì lệch gấp mười lần thì bị tính gấp một trăm lần. Đổi luật thì câu trả lời cũng đổi. Có luật chọn **trung vị**, tức là số đứng giữa khi xếp các số theo thứ tự:

| Ta làm nhỏ nhất | Với 10, 12, 11 | Khi thêm 110 |
|---|---:|---:|
| Tổng các bình phương | 11, trung bình | 35,75 |
| Tổng các khoảng lệch | 11, trung vị | 11,5 |
| Khoảng lệch lớn nhất | 11, chính giữa hai đầu | 60 |

(Với bốn số này, đoán số nào từ $11$ đến $12$ thì tổng các khoảng lệch cũng như nhau. Trung vị lấy điểm chính giữa hai số đứng giữa, là $11{,}5$.)

![Hình 6. Ba luật đặt câu trả lời ở đâu khi có một nhân chứng khai 110. Chỉ trung vị còn đứng gần những chiếc thước kia.](figs/06-vi.svg)

Vậy bình phương tối thiểu không tìm ra sự thật. Nó tìm câu trả lời tốt nhất theo một luật, và luật ấy do ta chọn. Trước khi tính, hãy hỏi nhân chứng lạ xem nó muốn nói gì. Alice lật chiếc thước lại. Mặt sau có ghi: mi-li-mét. Thì ra ngay từ đầu nó đã khai mười một xen-ti-mét, chỉ tại không ai hỏi nó đo bằng gì.

## Nhân chứng nói to

Thước của ông William còn một trò nữa. Trên mình thước còn có vạch chia từng nửa xen-ti-mét. Đọc theo vạch ấy thì không phải $x=12$ mà là $2x=24$. Vẫn là chuyện cũ. Nhưng bây giờ chỗ lệch nào của nó cũng lớn gấp đôi, bình phương lớn gấp bốn, và câu trả lời tốt nhất dời sang $11{,}5$, dù chẳng ai đo lại lần nào.

![Hình 7. Phương trình 2x = 24 kéo mạnh bằng bốn nhân chứng cùng đứng ở vạch 12. Điểm thăng bằng dời từ 11 sang 11,5.](figs/07-vi.svg)

Nếu vô tình thì đây là một cái bẫy: nhân riêng một phương trình với một số rồi mới dùng bình phương tối thiểu là đã đổi sang một câu hỏi khác. Nếu cố ý thì đây lại là một dụng cụ. Ai tin thước của ông William hơn hai chiếc kia thì cứ cho nó được tính bốn lần. Cách này gọi là **bình phương tối thiểu có trọng số**.

Người đo đạc ngắm một thửa ruộng từ nhiều góc cũng gặp chuyện khó như bác Henry. Chiếc điện thoại bắt được nhiều vệ tinh hơn mức cần cũng thế: nó phải tìm ra một vị trí từ những tín hiệu không hoàn toàn khớp nhau.

## Con đường đã đi

![Hình 8. Từ ba lời khai đến một con số.](figs/08-vi.svg)

Sáu giờ kém mười lăm, bác Henry gửi con số $11$ xuống cho thợ rèn. Oliver cho các nhân chứng ra về, chiếc thước sau bếp lò được về trước tiên.

::: {.verse}
**Lời quan tòa quên dặn**

| Số đo trừ số đoán ra,
| Phần dư còn lại mới là chỗ sai.
| Cộng ngay là hỏng cả bài,
| Bên thừa bên thiếu xóa hoài lẫn nhau.
| Bình phương trước, cộng về sau,
| Nơi nào tổng bé, dừng mau, chớ dời.
| Có ai la hét vang trời,
| Hỏi cho rõ chuyện rồi thời hãy tin.
:::

Với một ẩn, chỉ cần một đường cong có một chỗ thấp nhất. Nhưng bác Henry hiếm khi chỉ tìm một con số. Có hai ẩn, đường cong thành một thung lũng. Có sáu ẩn thì không ai vẽ nổi nữa. Liệu có cách nào đi thẳng tới điểm gần nhất mà không phải dò dẫm? Đó là câu chuyện tiếp theo.

## Bí mật toán học

> Cho ma trận $A$ có $m$ hàng, $n$ cột, và vector $\mathbf b$ gồm $m$ số.
>
> **Phần dư ứng với $\mathbf x$:** $\mathbf r=\mathbf b-A\mathbf x$. Bình phương độ dài của nó là $\lVert\mathbf r\rVert^2=r_1^2+r_2^2+\cdots+r_m^2$.
>
> **Nghiệm bình phương tối thiểu:** vector $\hat{\mathbf x}$ sao cho $\lVert\mathbf b-A\hat{\mathbf x}\rVert\le\lVert\mathbf b-A\mathbf x\rVert$ với mọi $\mathbf x$.
>
> **Định lý.** Luôn có ít nhất một nghiệm bình phương tối thiểu. Mọi nghiệm như thế có cùng một giá trị khớp $\mathbf p=A\hat{\mathbf x}$, là điểm của không gian cột của $A$ gần $\mathbf b$ nhất. Nếu $A\mathbf x=\mathbf b$ có nghiệm thì các nghiệm ấy chính là các nghiệm bình phương tối thiểu.
>
> **Trường hợp một ẩn, $x=b_1,\ \dots,\ x=b_m$:** $\hat x=\dfrac{b_1+b_2+\cdots+b_m}{m}$.

Ký hiệu $\lVert\mathbf r\rVert$ là độ dài của mũi tên $\mathbf r$, còn $\hat{\mathbf x}$ đọc là "x mũ". Câu chuyện bỏ qua một bước: không gian có số chiều bất kỳ đi qua gốc cũng có đúng một điểm gần nhất, giống như đường thẳng và mặt phẳng. Lý do vẫn là góc vuông mà ta sẽ gặp ở truyện sau.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hệ vô nghiệm | Ba chiếc thước thật thà | Giữ lại mọi số đo, dù chúng không khớp nhau |
| Không gian cột | Đường thẳng chứa mọi câu trả lời | Biết một câu trả lời nói được những gì |
| Phần dư | Nghe được trừ đi đoán ra | Biết câu trả lời lệch bao nhiêu |
| Bình phương tối thiểu | Tốn ít giấy vuông nhất | Chọn một câu trả lời từ nhiều lời khai |
| Trung bình | Chỗ thấp nhất của đường cong | Tìm một con số thay cho cả bộ số đo |
| Một giá trị khớp, nhiều nghiệm | Thanh đồng và cái mũ | Biết điều gì chưa hề được đo |
| Trọng số | Chiếc thước được tính bốn lần | Tin lời này hơn lời kia |

## Thử nghĩ xem

1. Chiếc thước sau bếp lò được khai lại, lần này bằng xen-ti-mét, và nó nói $11$. Câu trả lời tốt nhất có dời chỗ không? Tổng diện tích nhỏ nhất thay đổi thế nào?
2. Oliver bảo câu trả lời tốt nhất phải là một trong các số đã đo. Hãy tìm ba chiều dài cho thấy cậu nhầm.
3. Tổng diện tích nhỏ nhất có thể bằng $0$ không? Khi ấy ta biết gì về những chiếc thước, và câu trả lời đã chắc chắn đúng chưa?

::: {.answers}
**Lời giải.** 1. Với $10$, $12$, $11$ và $11$, trung bình vẫn là $11$. Chỗ lệch mới bằng $0$ nên tổng diện tích nhỏ nhất vẫn là $2$. Câu trả lời có thêm một người đồng tình, nhưng không dời đi đâu. 2. Chẳng hạn $10$, $12$ và $12{,}5$. Trung bình là $11{,}5$, không chiếc thước nào khai như vậy. 3. Có, khi mọi chiếc thước đều khai như nhau. Khi ấy chúng đồng ý với nhau, nhưng vẫn có thể cùng sai một kiểu, ví dụ vì ngọn nến đặt không đúng chỗ. Phần dư cho biết các nhân chứng lệch với câu trả lời bao nhiêu, chứ không cho biết câu trả lời lệch với sự thật bao nhiêu.
:::

## Ghi chú lịch sử

**Cái tên.** Tên gọi "bình phương tối thiểu" bắt đầu từ Adrien-Marie Legendre. Năm 1805, trong phần phụ lục của một cuốn sách về quỹ đạo sao chổi, ông đề nghị làm cho tổng bình phương các sai số nhỏ nhất. Theo lời ông, làm thế thì giữa các sai số có "một thứ cân bằng". Ông cũng chỉ ra điều ta vừa thấy với ba chiếc thước: trung bình của nhiều lần quan sát "chỉ là một hệ quả rất đơn giản" của phương pháp này. Bốn năm sau, Carl Friedrich Gauss viết rằng ông đã dùng nguyên tắc ấy từ năm 1795. Cả hai người đều có nhiều số đo hơn số ẩn, và không ai muốn đuổi nhân chứng nào ra khỏi tòa.

*Nguồn: A.-M. Legendre, "Phương pháp bình phương tối thiểu" (1805), theo bản dịch tiếng Anh và lời giới thiệu của H. A. Ruger và H. M. Walker.*
