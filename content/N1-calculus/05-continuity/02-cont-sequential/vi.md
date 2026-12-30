---
title: Hỏi những người đi bộ
form: 2
quote: "Đồng nghiệp của tôi trung thực, cẩn thận, chỉ phải cái nhầm. Anh ấy cũng viết y như thế về tôi."
by: "Viên thanh tra thứ hai, dòng cuối bản báo cáo"
---

Hai viên thanh tra đã xem cùng một tờ giấy, qua cùng một chiếc kính lúp, và từ hôm ấy họ không nói với nhau câu nào. Trong tủ của ông Gelsoth, hai bản báo cáo của họ nằm chồng lên nhau, ở giữa phải chèn một miếng bìa.

Tờ giấy ấy ghi lại cái ngày bác thợ xay ở thượng nguồn nghịch cửa cống. Nước lên rồi xuống giữa $230$ và $250$ xen-ti-mét, lúc đầu chậm, sau nhanh hơn, và càng gần trưa càng nhanh. Đúng trưa thì cây bút chịu thua. Sau trưa tờ giấy để trống, nên ở đây giữa trưa chỉ có láng giềng ở một bên.

![Hình 1. Tờ giấy gây cãi nhau. Càng gần trưa sóng càng ngắn, nhưng đợt nào cũng cao như nhau.](figs/01-vi.svg)

Bút thật thì đoạn cuối chỉ còn là một vệt xanh lem nhem. Ta cứ cho cây bút này hoàn hảo, để đợt sóng nào cũng còn đó, dù mảnh đến đâu.

Gọi $s$ là số giờ trước trưa. Đường cong cắt mức $240$ tại $s=1$, $\frac12$, $\frac13$, $\frac14$, v.v. Giữa hai lần cắt, nó lần lượt xuống đến $230$ rồi lên đến $250$.

"Nước tiến đến $240$," viên thanh tra thứ nhất viết. "Nước tiến đến $230$," người thứ hai viết ngay bên dưới. Không ai trách được họ là nói mò. Mà cũng không ai chơi hết được ván cược trên tường nhà ông Gelsoth với mọi sai số trên đời. Làm sao biết ai đúng, hay chẳng ai đúng cả?

## Những người đi về phía giữa trưa

Alice xem lại hai viên thanh tra đã làm gì. Mỗi người đặt kính xuống một lúc, rồi một lúc muộn hơn, rồi muộn hơn nữa. Cứ như có một người đi trên mặt giấy về phía giữa trưa, đến chỗ nào dừng cũng đọc to mực nước.

Cô bé đặt ra luật cho việc ấy. Một **người đi bộ** có các chỗ dừng đánh số $1, 2, 3, \ldots$ và một quy tắc cho biết chúng nằm ở đâu. Phải đứng ở nơi bút đã viết. Không được đứng vào đúng trưa. Và phải tiến đến trưa: khoảng cách từ các chỗ dừng đến trưa có giới hạn $0$. Những gì người ấy đọc lên gọi là báo cáo. Vậy một người đi bộ là một dãy thời điểm $t_1, t_2, t_3, \ldots$, còn báo cáo là dãy mực nước $h(t_1), h(t_2), h(t_3), \ldots$ Nếu báo cáo có giới hạn, chẳng hạn $240$, ta nói người ấy **mang về** số $240$. Báo cáo là cả một danh sách, còn số mang về chỉ là một số.

Trước hết cô cho ba người đi trên tờ giấy hiền lành hôm thứ Hai, ở đó $h(t)=240+4t+t^2$ và $t$ là số giờ sau trưa. Người đi đều dừng tại $\frac1n$. Người chia đôi đi từ phía buổi sáng, mỗi lần bớt đi một nửa quãng còn lại. Người thứ ba không quyết được nên ở phía nào, cứ nhảy từ bên này trưa sang bên kia.

![Hình 2. Ba người đi bộ trên tờ giấy thứ Hai. Các số là số thứ tự chỗ dừng của họ.](figs/02-vi.svg)

| Người đi bộ | Chỗ dừng thứ $n$ | Báo cáo ở chỗ dừng 5 | Báo cáo ở chỗ dừng 20 |
|---|---|---:|---:|
| đi đều | $1/n$ | 240,84 | 240,20 |
| chia đôi | $-1/2^n$ | 239,88 | 240,00 |
| nhảy qua lại | $(-1)^n/n$ | 239,24 | 240,20 |

Ba bản báo cáo khác nhau, mà cả ba người đều mang về $240$. Không phải tình cờ. Hôm thứ Hai, ván cược lúc nào cũng thắng được: sai số nêu ra là bao nhiêu thì cũng có một khoảng quanh trưa mà trong đó mọi mực nước đều đạt. Người đi bộ tiến đến trưa, nên kể từ một chỗ dừng nào đó anh ta ở hẳn trong khoảng ấy và không ra nữa. Từ đó về sau, đọc lên số nào cũng đạt.

Lấy sai số $1$ xen-ti-mét. Khoảng thời gian rộng $\frac15$ giờ mỗi bên. Chỗ dừng $5$ của người đi đều nằm đúng trên mép khoảng ấy, còn từ chỗ dừng $6$ anh ta ở hẳn bên trong. Vậy từ chỗ dừng $6$ trở đi, mực nước nào anh ta đọc lên cũng chắc chắn cách $240$ chưa đến một xen-ti-mét. Người khác có thể cần nhiều chỗ dừng hơn, nhưng rồi cũng vào được.

![Hình 3. Bên trái, người đi đều lọt vào khoảng thời gian sau chỗ dừng 5, chỗ nằm đúng trên mép. Bên phải là các mực nước anh ta đọc lên theo từng chỗ dừng.](figs/03-vi.svg)

Nếu giới hạn là $240$ thì mọi người đi bộ đều mang về $240$.

## Một trăm lá phiếu và một con mèo

Oliver muốn giải quyết vụ cãi nhau bằng cách bỏ phiếu. Cậu cho một trăm người đi trên tờ giấy ấy. Người đầu tiên dừng tại $\frac12$, $\frac13$, $\frac14$, v.v., y như viên thanh tra thứ nhất. Người kế tiếp bắt đầu từ $\frac13$, người sau nữa từ $\frac14$. Một trăm người đi tới trưa, một trăm người trở về với $240$, $240$, $240$. Oliver ngả mũ chào viên thanh tra thứ nhất.

Trong lúc đó Euclid đã giẫm phải đĩa mực. Con mèo đi ngang mặt bàn, rồi đi ngang cả tờ giấy về phía giữa trưa, chẳng vội gì. Khi nó đi khỏi, đáy sóng nào cũng có một dấu chân xanh, và ngoài các đáy sóng ra thì không có dấu nào. Alice đo lại. Các dấu chân nằm ở $\frac23$, $\frac27$, $\frac2{11}$ giờ trước trưa, v.v. Đó chính là những chỗ dừng mà viên thanh tra thứ hai đã ghi trong báo cáo.

![Hình 4. Dấu tròn: các chỗ dừng của viên thanh tra thứ nhất, đều ở mức 240. Dấu chân: đường đi của con mèo, luôn ở mức 230.](figs/04-vi.svg)

| Người đi bộ | Những chỗ dừng đầu tiên (giờ trước trưa) | Báo cáo |
|---|---|---|
| Thanh tra thứ nhất | $\frac12,\ \frac13,\ \frac14,\ \frac15$ | 240, 240, 240, 240 |
| Con mèo | $\frac23,\ \frac27,\ \frac2{11},\ \frac2{15}$ | 230, 230, 230, 230 |
| Một người thích đỉnh sóng | $\frac25,\ \frac29,\ \frac2{13},\ \frac2{17}$ | 250, 250, 250, 250 |

::: {.verse}
**Báo cáo của con mèo**

| Trăm người nối trăm người
|     Tới trưa rồi quay lại.
| "Hai trăm và bốn mươi!"
|     Ai cũng cho là phải.
|
| Con mèo không nói gì,
|     Bốn bàn chân xanh rực.
| Gặp đáy sóng là ghi
|     Một vết in, đúng mực.
:::

Con mèo đã xử xong vụ cãi nhau. Nếu tờ giấy có giới hạn lúc trưa thì ai đi bộ cũng phải mang về con số ấy, viên thanh tra hay con mèo cũng vậy. Đằng này một bên mang về $240$, một bên mang về $230$. Vậy không có giới hạn nào cả, không phải $240$, không phải $230$, cũng không phải số nào ở giữa. Mỗi viên thanh tra kể đúng về chuyến đi của mình, và nói sai về giữa trưa.

Một trăm người của Oliver chẳng thêm được gì, vì họ giẫm lên đúng vết chân của nhau. Điều đáng nhớ là thế này: **hai người đi bộ có báo cáo tiến đến hai số khác nhau là đủ chứng minh rằng không có giới hạn**. Chỉ khác nhau từng dòng trong báo cáo thì chưa đủ. Ba bản báo cáo hôm thứ Hai cũng khác nhau, mà vẫn tiến đến cùng một số. Muốn chứng minh, ta chẳng cần sai số, chẳng cần khoảng thời gian, chỉ cần chọn khéo hai con đường.

Một người cũng có thể đủ, nếu người ấy không ổn định được. Hôm thứ Sáu nước đứng ở $230$ cho đến trưa, sau trưa ở $238$. Người nhảy qua lại đọc $230$, $238$, $230$, $238$ mãi không thôi, mà đọc như thế thì không tiến đến số nào.

![Hình 5. Tờ giấy thứ Sáu và người nhảy qua lại. Anh ta bước từ bên này sang bên kia, báo cáo cũng nhảy theo.](figs/05-vi.svg)

Nếu bắt mọi người ở lại phía trước trưa thì ai cũng mang về $230$. Đó là giới hạn trái. Cũng vậy, những người đi xa mãi, vượt qua mọi ngày, sẽ kiểm tra giới hạn ở vô cực.

## Kẻ phá đám

Vậy là người đi bộ chứng minh được rằng không có giới hạn. Thế còn khi có giới hạn, họ chứng minh được không? Giả sử tất cả những người đi bộ có thể có trên đời đều trở về với $240$. Khi ấy ván cược có thắng với mọi sai số không?

Nghe chưa chắc lắm. Một khoảng thời gian đầy những khoảnh khắc, còn mỗi người đi bộ chỉ chạm vào một hàng thưa thớt. Giáo sư Abel bảo Alice nhìn từ đầu bên kia. Nếu ván cược thua thì sự việc trông ra sao?

Thua nghĩa là thua với một sai số nào đó, chẳng hạn $5$ xen-ti-mét, và với sai số ấy không khoảng thời gian nào dùng được. Lấy khoảng rộng một giờ. Nó không dùng được, tức là đâu đó trong ấy có một lúc sai, khi mực nước cách $240$ từ $5$ xen-ti-mét trở lên. Đặt một bàn chân vào đó: chỗ dừng $1$. Thu lại còn đúng nửa giờ. Khoảng này cũng không dùng được, nên trong ấy cũng có một lúc sai, đó là chỗ dừng $2$. Khoảng rộng đúng một phần ba giờ cho chỗ dừng $3$, và cứ thế tiếp tục.

![Hình 6. Dựng kẻ phá đám trên tờ giấy gây cãi nhau. Khoảng nào cũng có một lúc sai, và hắn đặt chân đúng vào đó.](figs/06-vi.svg)

Chính những ván thua đã dựng nên một người đi bộ. Chỗ dừng thứ $n$ của hắn cách trưa chưa đến $\frac1n$ giờ, nên hắn tiến đến trưa đúng luật. Còn số nào hắn đọc lên cũng sai ít nhất $5$ xen-ti-mét, nên báo cáo của hắn không tiến đến $240$. Trên tờ giấy gây cãi nhau, hắn có thể dừng tại $\frac23$, $\frac25$, $\frac27$, $\frac29$ và đọc $230$, $250$, $230$, $250$, số nào cũng cách $240$ đúng $10$.

Giờ hãy lật ngược lại. Hễ có một ván thua thì có một kẻ phá đám. Vậy nếu không có kẻ phá đám nào, nếu quả thật mọi người đi bộ đều mang về $240$, thì không ván nào thua, và $240$ là giới hạn. Hai cách nói là một: mọi ván cược đều thắng, và mọi người đi bộ đều mang về cùng một số. Đây là **tiêu chuẩn dãy** của giới hạn.

Câu ấy đứng được là nhờ chữ "mọi". Một trăm người cùng mang về một số thì chưa chứng minh gì, một triệu người cũng thế. Muốn dùng người đi bộ để chứng minh có giới hạn, bạn phải nói về một người tùy ý, mà bạn chỉ biết rằng người đó tiến đến trưa và không đứng vào đúng trưa.

## Cái máy cũng chỉ là một người đi bộ

Oliver nhờ người ta nhập công thức của tờ giấy vào máy tính, rồi cho máy tiến đến giữa trưa theo cách ai cũng làm, với $0{,}1$; $0{,}01$; $0{,}001$.

| Máy thử | lần 1 | lần 2 | lần 3 | Có vẻ tiến đến |
|---|---:|---:|---:|---:|
| 0,1; 0,01; 0,001 | 240,00 | 240,00 | 240,00 | 240 |
| 0,3; 0,03; 0,003 | 231,34 | 231,34 | 231,34 | 231,34 |

Dòng thứ nhất trông như giới hạn chắc chắn nhất thế gian, đúng đến chữ số cuối. Rồi cậu bắt đầu từ $0{,}3$ và được dòng thứ hai, cũng chắc chắn hệt như thế. Máy tính bò tới một điểm bằng các lũy thừa của mười thì cũng chỉ là một người đi bộ, dù nó in ra bao nhiêu chữ số. Nó có thể khiến bạn đoán rằng có giới hạn. Nếu hai con đường cho hai kết quả, nó cho bạn biết rằng không có giới hạn. Nhưng nó không bao giờ cho bạn biết chắc là có.

Người đi bộ còn một ích lợi nữa, nên họ sẽ ở lại với ta đến hết cuốn sách. Một quy tắc về giới hạn của dãy số thường trở thành quy tắc về giới hạn của hàm số: ta giao nó cho một người đi bộ tùy ý mang theo.

## Con đường đã đi

![Hình 7. Hai mũi tên là hai chiều của tiêu chuẩn dãy. Bên dưới là hai phép thử mà ta làm được thật.](figs/07-vi.svg)

Trong tất cả những người ấy, Alice chỉ làm thơ tặng kẻ phá đám. Cô nghĩ, ai chịu khó đến thế để được nói sai thì cũng đáng có một bài.

::: {.verse}
**Bài ca của kẻ phá đám**

| Cho tôi một khoảng thật dài,
|     Thế nào cũng có chỗ sai tôi dừng.
| Thu còn một nửa, chớ mừng,
|     Trong kia tôi vẫn chưa từng hết sân.
|
| Bước nào cũng sát trưa dần,
|     Mà tôi báo số chẳng gần số anh.
| Ván nào phần thắng cũng dành
|     Cho anh, tôi hết đất, đành về thôi.
:::

Ông Gelsoth rút miếng bìa ra và đặt hai bản báo cáo cạnh nhau. Trong gian phòng phía sau của trạm có một cây bút thứ ba, không có phao và chưa bao giờ chạm nước. Nó chỉ viết theo lời hai cây bút khác. Nếu đến trưa hai cây kia dừng yên, cây thứ ba có dừng yên theo không?

## Bí mật toán học

> Cho hàm số $f$ có tập xác định $D$, và cho $a$ là một điểm tụ của $D$, nghĩa là trong mọi khoảng quanh $a$ đều có điểm của $D$ khác $a$.
>
> **Tiêu chuẩn dãy.** $\lim\limits_{x\to a}f(x)=L$ khi và chỉ khi, với mọi dãy $(x_n)$ trong $D$ mà $x_n\ne a$ và $x_n\to a$,
>
> $$f(x_n)\to L$$
>
> **Cách chứng tỏ không có giới hạn.** Nếu hai dãy như thế cho $f(x_n)\to L$ và $f(y_n)\to M$ với $L\ne M$, hoặc nếu với một dãy nào đó $f(x_n)$ phân kỳ, thì $f$ không có giới hạn tại $a$.
>
> **Ví dụ.** $f(x)=\sin\dfrac\pi x$ không có giới hạn tại $0$: nó bằng $0$ tại mọi $\dfrac1n$ và bằng $-1$ tại mọi $\dfrac2{4n-1}$.
>
> Tiêu chuẩn này cũng đúng cho giới hạn một bên (mọi $x_n$ ở về bên đó) và cho giới hạn tại vô cực ($x_n\to\infty$).

Cách đọc các ký hiệu: $(x_n)$ là một dãy, tức là người đi bộ, còn $x_n$ là chỗ dừng thứ $n$. Mũi tên trong $x_n\to a$ nói rằng dãy có giới hạn $a$. Chữ phân kỳ nói rằng dãy không có giới hạn. Ký hiệu $\sin$ đọc là "sin", thuộc về một làn sóng lên xuống giữa $-1$ và $1$. Một chương sau sẽ nói rõ nó là gì. Ở đây chỉ cần biết nó bằng $0$ tại mọi bội nguyên của số $\pi$, và ở chính giữa hai bội liền nhau nó lần lượt bằng $1$ rồi $-1$. Tờ giấy gây cãi nhau là $240+10\sin\dfrac\pi s$. Chẳng hạn với $s=\frac13$ thì $\frac\pi s$ bằng $3\pi$, một bội nguyên của $\pi$. Ở đó sóng bằng $0$, nên mực nước là $240$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Người đi bộ | Những bước chân trên giấy tiến đến giữa trưa | Biến câu hỏi về hàm số thành câu hỏi về dãy số |
| Có giới hạn thì ai cũng mang về số ấy | Ba người đi bộ và một con số | Tính giới hạn theo con đường nào tiện nhất |
| Hai người mang về hai số khác nhau | Dấu tròn ở mức 240, dấu chân ở mức 230 | Chứng minh rằng không có giới hạn |
| Kẻ phá đám | Mỗi khoảng thời gian một bước chân sai | Hiểu vì sao "mọi người đều mang về 240" là đủ |
| Chỉ một con đường | Cái máy ba lần in ra 240 | Không vội tin vào nhiều chữ số |

## Thử nghĩ xem

1. Trên một tờ giấy nọ, hai người đi bộ cùng mang về $7$. Bạn biết được gì về giới hạn?
2. Trên tờ giấy gây cãi nhau, có người đi bộ nào mang về được con số $245$ không?
3. Một đường cong cao $1$ tại mọi thời điểm là phân số và cao $0$ tại mọi thời điểm khác. Cho một người đi tới $0$ với các chỗ dừng $\frac1n$, người kia với các chỗ dừng $\frac{\sqrt2}n$. Họ mang về những số nào? (Ở Chương 1, truyện "Bến đò không có vạch", ta đã thấy $\sqrt2$ không phải là phân số.)

::: {.answers}
**Lời giải.** 1. Chỉ biết rằng nếu có giới hạn thì nó bằng $7$. Vẫn có thể có người thứ ba mang về số khác. 2. Có. Đợt sóng nào lên từ $240$ đến $250$ cũng đi qua $245$, nên ở mỗi đợt anh ta đặt một chân vào đúng chỗ ấy. Với mỗi mức từ $230$ đến $250$ đều có một người đi bộ sẵn sàng thề là đúng. 3. Người thứ nhất lần nào cũng đọc $1$ và mang về $1$. Số $\frac{\sqrt2}n$ không bao giờ là phân số, vì $n$ lần một phân số vẫn là phân số, mà $\sqrt2$ thì không phải. Nên người thứ hai lần nào cũng đọc $0$ và mang về $0$. Vậy tại $0$ không có giới hạn. Ta sẽ còn gặp lại đường cong này.
:::

## Ghi chú lịch sử

**Giới hạn cũng là một chuyến đi bộ.** Khi giải thích chữ giới hạn trong cuốn giáo trình năm 1821, Augustin-Louis Cauchy không bắt đầu bằng các dải và các khoảng. Ông nói về những giá trị nối tiếp nhau. Ông viết rằng nếu các giá trị lần lượt gán cho một biến tiến gần mãi đến một giá trị cố định, đến mức cuối cùng chúng khác nó ít bao nhiêu tùy ý, thì giá trị ấy gọi là giới hạn của tất cả những giá trị kia. Nghe rất giống những người đi bộ của Alice. Cũng trong cuốn sách đó ông dùng cả chữ $\varepsilon$. Ngày nay ta biết hai cách nói ấy là một, nhờ kẻ phá đám.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", mục "Limit", MacTutor, Đại học St Andrews.*
