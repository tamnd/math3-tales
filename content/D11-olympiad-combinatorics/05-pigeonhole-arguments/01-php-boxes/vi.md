---
title: Phiếu của bạn số mấy?
form: 2
quote: "Ở đây chưa bao giờ mất chiếc áo nào. Chỉ có vài chiếc theo nhầm người khác về nhà."
by: "Tấm biển treo trên quầy gửi áo"
---

Chưa cần nhìn, bà Jorlisk đã biết có hai chiếc áo treo chung một móc, và khách trên cầu tàu coi đó là một tật xấu. Bà giữ phòng gửi áo của Phố Thách Đố: một căn phòng dài dưới gầm cầu thang, có một cái quầy, bốn mươi móc áo và mùi len ẩm. Tối hôm ấy bà đã nhận bốn mươi mốt chiếc áo. Một bà khách chồm qua quầy, hỏi áo của mình có được treo riêng một móc không. Bà Jorlisk đang đơm cúc, không buồn quay lại, chỉ đáp rằng đâu đó trên tường có hai chiếc áo đang ở chung. Bà khách hỏi ở móc nào. Bà Jorlisk bảo chịu, không biết.

Alice và Oliver thì hiểu ngay, vì hai bạn đã gặp ý này trong một tập truyện trước, ở một chuồng bồ câu. Nếu móc nào cũng chỉ treo nhiều nhất một áo thì bốn mươi móc chỉ treo được nhiều nhất bốn mươi áo. Mà có tới bốn mươi mốt. Vậy phải có một móc treo ít nhất hai chiếc. Đó là **nguyên lý Dirichlet**, còn gọi là nguyên lý chuồng bồ câu: món nhiều hơn hộp thì có hai món nằm chung một hộp.

Mẹo ấy hay thật, nhưng chỉ khi móc đã bắt sẵn lên tường, ai cũng đếm được. Khổ nỗi phần lớn câu đố lại không kèm theo móc áo. Phải có người tự đóng móc lên trước đã, và bà Jorlisk đang để dành đúng một câu đố như thế.

## Bảy tấm phiếu bất kỳ

Trên quầy có một cái bát to đựng phiếu gửi áo cũ. Mỗi phiếu ghi một số nguyên dương, không có hai phiếu nào trùng số. Bà Jorlisk đẩy cái bát về phía cậu bé Oliver và rủ cậu đánh cuộc. Cậu cứ lấy bảy phiếu bất kỳ. Thế nào trong bảy phiếu ấy cũng có hai phiếu mà tổng hoặc hiệu có chữ số cuối là $0$.

Luật chơi rất ngắn. Chọn hai phiếu rồi cộng hai số, hoặc lấy số lớn trừ số bé. Kết quả phải là $10$, $20$, $30$ hay một số khác có chữ số cuối là $0$. Chỉ cần một cặp như thế là bà Jorlisk thắng. Oliver được nhìn vào bát bao lâu tùy thích và chọn ra bảy phiếu làm khó bà nhất. Nếu bà thua, cậu được mặc về nhà bất kỳ chiếc áo nào cậu muốn. Nếu cậu thua, cậu phải giương chiếc ô mà mười một năm nay không ai đến nhận, rồi che ô đi tới đi lui cho đến giờ đóng cửa.

![Hình 1. Bảy tấm phiếu của Oliver. Có cặp nào mà tổng hoặc hiệu có chữ số cuối là 0 không?](figs/01-vi.svg)

Cứ để cậu đứng đó một lát, còn bạn hãy tự thử xem. Viết ra bảy số nguyên dương khác nhau, to đến mấy, khó ưa đến mấy cũng được, và cố giành lấy chiếc áo. Viết xong thì xem lại từng cặp một.

## Mười móc thì thừa

Oliver không chọn bừa. Cậu bảo rằng khi cộng hay trừ hai số, chữ số cuối của kết quả chỉ phụ thuộc vào hai chữ số cuối. Phần còn lại của mỗi số, dù dài như đoàn tàu, cũng chỉ gồm toàn chục, mà thêm hay bớt mấy chục thì chữ số cuối vẫn thế. Thế là cậu hình dung mười cái móc ghi từ $0$ đến $9$, phiếu nào thì treo vào móc mang chữ số cuối của phiếu ấy. Hai phiếu chung một móc là hỏng việc của cậu: $61$ và $21$ đều có chữ số cuối là $1$, mà $61-21=40$.

Vậy nên cậu lấy bảy phiếu có bảy chữ số cuối khác nhau. Phiếu nào cũng được một móc riêng, lại còn thừa ba móc trống.

![Hình 2. Mười móc của Oliver. Bảy phiếu treo riêng, các móc 0, 2 và 9 bỏ trống.](figs/02-vi.svg)

Cậu đang ngắm nghía một chiếc áo khoác xanh có cúc đồng thì bà Jorlisk đặt phiếu $73$ cạnh phiếu $207$. Tổng là $280$.

Cậu trả bảy phiếu vào bát, lấy bảy phiếu khác rồi lại thua, và sau lần thứ ba thì cậu cầm ô. Nhưng thua ba ván chưa phải là lý do để bà Jorlisk lúc nào cũng thắng. Bao giờ cũng còn những bộ bảy phiếu chưa ai thử. Mà mấy cái móc của Oliver lại không giải thích được vận rủi của cậu. Có mười móc thì phải mười một phiếu mới chắc chắn có hai phiếu chung móc, trong khi bà Jorlisk chỉ xin bảy. Ý nghĩ của cậu gãy ở đúng chỗ này: mười hộp cho bảy món thì chẳng hứa hẹn gì cả.

## Phiếu này chờ phiếu nào

Cô bé Alice thì không nhìn cả con số. Cô hỏi từng tấm phiếu một câu: đang chờ ai đấy?

Phiếu $61$ chờ một số khác cũng có chữ số cuối là $1$, vì khi ấy hiệu có chữ số cuối là $0$. Phiếu ấy còn chờ cả những số có chữ số cuối là $9$, vì khi ấy tổng có chữ số cuối là $0$: $61+39=100$. Thế một phiếu có chữ số cuối là $9$ thì chờ ai? Chờ một số $9$ khác, hoặc một số $1$. Hóa ra hai loại phiếu này chờ đúng những người bạn như nhau. Vậy thì cần gì đến hai cái móc?

Alice cầm bút chì nối những chữ số có thể ở chung. Đó là những cặp có tổng bằng $10$: $1$ với $9$, $2$ với $8$, $3$ với $7$, $4$ với $6$. Chữ số $5$ muốn ghép thì phải ghép với $5$, tức là với chính mình. Chữ số $0$ cũng chỉ hợp với một số $0$ khác.

![Hình 3. Mười chữ số xếp thành vòng tròn. Mỗi đoạn thẳng nối hai chữ số có tổng bằng 10. Chữ số 0 và chữ số 5 đứng một mình.](figs/03-vi.svg)

Mười chữ số, mà giờ chỉ còn sáu móc. Phiếu nào cũng vẫn có chỗ, vì mỗi chữ số nằm trên đúng một móc. Và hễ hai phiếu gặp nhau trên một móc, bất kể là hai phiếu nào, thì bà Jorlisk có cặp của bà:

| Móc | Hai phiếu có chữ số cuối giống nhau | Hai phiếu có chữ số cuối khác nhau |
|---|---|---|
| 1 hoặc 9 | 61 − 21 = 40 | 61 + 39 = 100 |
| 2 hoặc 8 | 52 − 12 = 40 | 52 + 18 = 70 |
| 3 hoặc 7 | 73 − 13 = 60 | 73 + 207 = 280 |
| 4 hoặc 6 | 84 − 24 = 60 | 134 + 156 = 290 |
| 5 | 75 − 45 = 30 | không xảy ra |
| 0 | 80 − 30 = 50 | không xảy ra |

Bảy phiếu treo lên sáu móc. Vậy có một móc treo ít nhất hai phiếu, và hai phiếu ấy là một cặp bà Jorlisk cần. Lý lẽ này không đụng đến tấm phiếu cụ thể nào, nên đúng với mọi bộ bảy phiếu lấy từ trong tô, và đúng với cả những phiếu chưa ai in ra.

![Hình 4. Vẫn bảy phiếu ấy trên sáu móc của Alice. Có hai móc treo chung, mỗi móc cho một cặp: 73 + 207 = 280 và 134 + 156 = 290.](figs/04-vi.svg)

Phần lớn câu đố loại này đều tốn công ở chỗ ấy. Hộp thì phải tự đóng lấy, đóng xong thì kiểm tra ba điều. Món nào cũng phải có hộp của mình. Số hộp phải ít hơn số món. Và hai món bất kỳ nằm chung một hộp phải đúng là cặp mà ta đang tìm. Mười móc của Oliver đạt điều thứ nhất và điều thứ ba, chỉ trượt điều thứ hai.

## Điều sáu cái móc không nói

Từ lúc ấy Oliver đi tới đi lui dưới chiếc ô, và ai cũng phải nép sang một bên, vì ở trong nhà thì một chiếc ô giương rộng chiếm khá nhiều chỗ. Cậu chỉ muốn biết ít ra là hai phiếu nào đã làm cậu thua, trước khi bày phiếu lên quầy. Mấy cái móc không nói. Chúng chỉ bảo rằng bộ bảy phiếu nào cũng có một cặp. Cặp nào và có bao nhiêu cặp thì chúng để ngỏ. Ở Hình 4 thì có hai.

::: {.verse}
**Bốn mươi mốt chiếc áo**

| Áo kia khoe với cả nhà:
| "Một mình một móc, riêng ta chỗ này."
| Bốn mươi chiếc móc đã đầy,
| Còn thêm chiếc nữa, biết xoay chỗ nào?
| Bà rằng: "Chung móc, không sao,
| Móc nào thì chịu, tôi nào có trông.
| Ít ra một móc treo chung,
| Muốn hay, chịu khó đi lùng mà xem."
:::

Mấy cái móc cũng không bảo rằng bảy là số nhỏ nhất. Muốn biết điều đó phải có nửa thứ hai của lý lẽ: sáu tấm phiếu làm cho bà Jorlisk thua. Sáu phiếu thì có thể treo riêng, mỗi phiếu một móc. Thế là Alice lấy ở mỗi móc một phiếu: $10$, $11$, $12$, $13$, $14$ và $15$.

![Hình 5. Sáu phiếu của Alice, ghi cả ở bên trái và ở trên. Phía trên đường chéo là các tổng, phía dưới là các hiệu. Không số nào có chữ số cuối là 0.](figs/05-vi.svg)

Hai phiếu trong số này có tổng từ $21$ đến $29$ và hiệu từ $1$ đến $5$. Chẳng kết quả nào có chữ số cuối là $0$, nên gặp sáu phiếu này thì bà Jorlisk thua. Với bảy phiếu bà luôn thắng, với sáu phiếu bà có thể thua. Phải có đủ cả hai nửa mới nói được rằng bảy là số nhỏ nhất.

Nhiều phiếu hơn thì vẫn sáu cái móc ấy nói được nhiều hơn. Mỗi móc hai phiếu, sáu móc là mười hai phiếu, nên khi có mười ba phiếu, ít nhất ba phiếu phải chung một móc.

## Khi mỗi món là cả một nhóm

Bây giờ bà Jorlisk mới cất kim. Bà còn một ván nữa. Lấy mười phiếu khác nhau, phiếu nào cũng là số có hai chữ số, chẳng hạn

$$12,\ 23,\ 31,\ 38,\ 45,\ 57,\ 64,\ 71,\ 86,\ 99.$$

Khi ấy bao giờ cũng tìm được hai nhóm phiếu không có phiếu nào chung mà tổng lại bằng nhau. Ở đây, nhóm gồm $12$ và $45$ có tổng bằng nhóm chỉ có mỗi phiếu $57$. Nhưng với mười phiếu nào cũng phải thế sao?

Lần này hộp không khó đoán: hộp là các tổng. Tổng ít nhất là $10$, nhiều nhất là $90+91+\dots+99=945$. Thế là có $936$ hộp, mà phiếu thì vỏn vẹn mười. Cái khéo là đem treo thứ khác lên. Mỗi phiếu trong mười phiếu có thể vào nhóm hoặc không, nên có $2\cdot2\cdots2=2^{10}=1024$ cách chọn. Trong đó có một nhóm chẳng có phiếu nào, ta bỏ ra. Vậy có $1023$ nhóm đi tìm chỗ trong $936$ hộp, và phải có hai nhóm khác nhau cùng tổng. Nếu hai nhóm có phiếu chung, ta rút những phiếu ấy khỏi cả hai, hai tổng vẫn bằng nhau. Rút xong, không nhóm nào rỗng cả: nhóm rỗng có tổng bằng $0$, kéo theo nhóm kia cũng rỗng, và hóa ra hai nhóm ngay từ đầu đã là một.

Với chín phiếu thì có $2^9-1=511$ nhóm, còn tổng chạy từ $10$ đến nhiều nhất là $855$. Đó là $846$ hộp, chẳng nhóm nào phải ở chung với nhóm nào. Lúc này nguyên lý im lặng. Có thể vẫn có hai nhóm như thế.

Vậy mười là con số mà những cái hộp này chứng minh được. Đó chưa phải là số nhỏ nhất. Thật ra chín phiếu đã đủ, nhưng muốn biết điều đó phải có một lý lẽ tinh hơn, và ở đây ta không đưa ra. Phần ghi chú lịch sử cho biết có thể tìm ở đâu.

![Hình 6. Mười phiếu có số nhóm nhiều hơn số tổng. Chín phiếu thì ít hơn.](figs/06-vi.svg)

| Ván cuộc | Món | Hộp | Món có nhiều hơn hộp không? |
|---|---|---|---|
| Hai áo chung một móc | 41 chiếc áo | 40 móc | Có |
| Bảy phiếu, cách của Oliver | 7 phiếu | 10 chữ số | Không, nên im lặng |
| Bảy phiếu, cách của Alice | 7 phiếu | 6 móc | Có |
| Mười phiếu, tổng bằng nhau | 1023 nhóm | 936 tổng | Có |
| Chín phiếu, tổng bằng nhau | 511 nhóm | 846 tổng | Không, nên im lặng |

Có một dấu hiệu để nhận ra loại câu đố này. Câu đố hứa rằng *thế nào cũng có hai thứ* giống nhau ở điểm nào đó, lấy kiểu gì cũng vậy, mà không bảo là hai thứ nào. Gặp lời hứa như thế, hãy đi tìm hộp, và số hộp phải ít hơn số món ít nhất một cái.

## Con đường đã đi

![Hình 7. Từ dấu hiệu trong câu đố đến hai món chung một hộp.](figs/07-vi.svg)

Bà Jorlisk cắn đứt sợi chỉ rồi hát cho chiếc cúc nghe, để cúc nhớ mà bám cho chắc.

::: {.verse}
**Ba câu hỏi trước khi treo**

| Muốn treo, trước hết hỏi
| Món cần treo là gì.
| Áo, phiếu hay từng nhóm,
| Nói cho rõ ngay đi.
|
| Móc phải ít hơn món,
| Món nào cũng có nơi.
| Hai món chung một móc
| Phải hợp ý mới thôi.
|
| Món nhiều hơn số móc,
| Ắt có chỗ treo đôi.
| Sáu phiếu mà sáu móc
| Thì chưa chắc, bạn ơi.
:::

Oliver quay lại định nói gì đó, và chiếc ô cũng quay theo. Chiếc ô gạt cái bát văng khỏi quầy, và cái bát rơi tõm vào xô nước lau sàn của bà Jorlisk. Phiếu ướt thì phải hong. Trước lò sưởi có một khoảng sàn vuông gồm mười sáu viên gạch, và Oliver đặt các phiếu từ $1$ đến $16$ lên đó, mỗi viên một phiếu, vớt được phiếu nào thì đặt phiếu ấy. Bà Jorlisk nhìn rồi lắc đầu: số $2$ nằm cạnh số $15$, mà bà thì thích hàng xóm phải hợp nhau. Liệu có cách nào xếp mười sáu số ấy để không có hai hàng xóm nào chênh nhau nhiều không?

## Bí mật toán học

> **Nguyên lý Dirichlet.** Nếu $n$ món nằm trong $k$ hộp và $n>k$ thì có một hộp chứa ít nhất hai món. Tổng quát hơn, hộp đầy nhất chứa ít nhất $\dfrac nk$ món.
>
> **Hộp tốt.** Món nào cũng có hộp. Số hộp ít hơn số món. Hai món bất kỳ trong cùng một hộp là một cặp đúng như ta đang tìm.
>
> **Bảy tấm phiếu.** Trong bảy số nguyên dương bất kỳ luôn có hai số mà tổng hoặc hiệu có chữ số cuối là $0$. Các hộp là những chữ số cuối $\{1,9\}$, $\{2,8\}$, $\{3,7\}$, $\{4,6\}$, $\{0\}$, $\{5\}$. Sáu số thì chưa đủ.
>
> **Điều nguyên lý không nói:** hộp nào bị chung, và có bao nhiêu hộp như thế.

Cách đọc các ký hiệu: $n$ là số món, $k$ là số hộp. Dấu ngoặc nhọn gom những chữ số treo chung một móc. Phân số $\frac nk$ là số món trung bình trong một hộp. Nếu hộp nào cũng ít hơn trung bình thì cộng lại sẽ không đủ $n$ món. Với mười ba phiếu và sáu móc, $\frac{13}6$ lớn hơn $2$ một chút, mà số phiếu là số nguyên, nên móc đầy nhất có ít nhất $3$ phiếu.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Nguyên lý Dirichlet | 41 chiếc áo trên 40 móc | Biết có hai món ở chung mà không cần nhìn |
| Hộp tốt | Chữ số 1 và 9 chung một móc | Gom những thứ hợp nhau vào một chỗ |
| Đếm các nhóm | 1023 nhóm và 936 tổng | Món không nhất thiết là vật bày trên bàn |
| Nửa còn lại | Các phiếu 10, 11, 12, 13, 14, 15 | Cho thấy bớt đi một món là không đủ |
| Nguyên lý im lặng | Bảy phiếu trên mười móc | Món ít hơn hộp thì chưa chứng minh được gì |

## Thử nghĩ xem

1. Tại sao chữ số $0$ và chữ số $5$ không được ở chung một móc? Nếu được thì chỉ cần năm móc.
2. Nếu bà Jorlisk chỉ cho dùng hiệu, không cho dùng tổng, bà cần bao nhiêu phiếu?
3. Còn nếu bà chỉ cho dùng tổng, không cho dùng hiệu, thì bà cần bao nhiêu phiếu?

::: {.answers}
**Lời giải.** 1. Một số có chữ số cuối là $0$ và một số có chữ số cuối là $5$ cho tổng và hiệu đều có chữ số cuối là $5$. Vậy hai phiếu trên móc ấy chưa chắc là một cặp bà cần, và điều thứ ba không đạt. 2. Mười một. Bây giờ chỉ hai chữ số cuối giống nhau mới có ích, nên mười móc của Oliver lại là hộp đúng. Mười phiếu có mười chữ số cuối khác nhau cho thấy mười phiếu chưa đủ. 3. Bao nhiêu cũng không đủ. Nếu phiếu nào cũng có chữ số cuối là $1$ thì tổng của hai phiếu luôn có chữ số cuối là $2$, dù có bao nhiêu phiếu đi nữa.
:::

## Ghi chú lịch sử

**Mười số có hai chữ số.** Ván cuộc với mười tấm phiếu chính là bài đầu tiên của kỳ thi Olympic Toán quốc tế năm 1972. Đề bài yêu cầu chứng minh rằng từ mười số khác nhau có hai chữ số, luôn chọn được hai nhóm không có phần tử chung mà tổng các số trong hai nhóm bằng nhau. Đề nói đến mười con số, nói đến hai nhóm, nhưng không nhắc gì đến hộp. Ai muốn giải phải tự nhận ra rằng thứ cần đếm là các nhóm, như bà Jorlisk đã làm khi cất kim đi.

*Nguồn: [Fourteenth International Olympiad, 1972](https://www.imo-official.org/assets/documents/problems/1972/1972_eng.pdf), bài 1.*

**Chín phiếu, và tám phiếu.** Ván thứ hai thật ra cần bao nhiêu phiếu có hai chữ số? Tám phiếu có thể chưa đủ. Các phiếu $40$, $60$, $71$, $77$, $80$, $82$, $83$, $84$ lập thành $255$ nhóm, và không có hai nhóm nào cùng tổng. Chín phiếu thì luôn đủ. Người ta biết rằng nếu chín số nguyên dương có mọi nhóm đều khác tổng thì số lớn nhất ít nhất là $161$, mà không phiếu nào có hai chữ số lại lớn đến thế. Paul Erdős đặt câu hỏi số lớn nhất ấy có thể nhỏ đến đâu, và John Conway cùng Richard Guy tìm ra những bộ số tốt vào thập niên 1960. Dãy các giá trị nhỏ nhất bắt đầu bằng $1, 2, 4, 7, 13, 24, 44, 84, 161$. Tám tấm phiếu ở trên chính là bộ của Conway và Guy ứng với $84$.

*Nguồn: [OEIS, dãy A276661](https://oeis.org/A276661).*

**Ngăn kéo có trước bồ câu.** Nguyên lý này không phải lúc nào cũng có bồ câu. Người ta gắn nguyên lý với Dirichlet và năm 1834, còn tên tiếng Đức là Schubfachprinzip, nghĩa là nguyên lý ngăn kéo. Tiếng Pháp và tiếng Bồ Đào Nha cũng nói đến ngăn kéo. Trong tiếng Anh, tên gọi chuồng bồ câu xuất hiện ở một bài báo của Raphael Robinson, trong một chú thích cuối trang, ngay cạnh tên tiếng Đức. Ông trình bày bài ấy năm 1940, và bài được in năm 1941. Tên nào cũng nhắc đến một món đồ mà ai đó đã đóng sẵn. Với câu đố bảy tấm phiếu, thứ còn thiếu lại chính là món đồ ấy.

*Nguồn: MacTutor, Đại học St Andrews, [Earliest known uses of some of the words of mathematics, P](https://mathshistory.st-andrews.ac.uk/Miller/mathword/p/).*
