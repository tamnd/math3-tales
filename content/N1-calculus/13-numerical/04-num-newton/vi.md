---
title: Trượt theo tiếp tuyến
form: 2
quote: "Ai cũng bảo tôi dài. Chẳng ai hỏi tôi dài bao nhiêu, mà tôi thì đã đến sớm những hai mươi phút."
by: "Lá thư của Sở Thủy lợi"
---

Lá thư đủng đỉnh trên đường ba ngày, đến nơi mới giục cuống lên. Quả bóng của các vị chìm sâu bao nhiêu? Sở Thủy lợi viết. Xin cho đủ mười chữ số, trước mười hai giờ trưa nay. Người đưa thư ngồi xuống bậc cửa chờ câu trả lời. Lúc ấy là mười hai giờ kém hai mươi.

Sở làm loại bóng này cho mọi cửa cống trên sông và sắp in một bảng số. Hôm thứ Ba, ở đây hai bạn đã tìm ra độ sâu chính xác đến một phần mười milimét, bằng cách chia đôi. Độ sâu $d$, tính bằng đêximét, là số nằm giữa 1 và 2 sao cho

$$d^2(3-d)-2{,}4=0$$

Dưới 0 thì bóng chưa đủ sâu, trên 0 thì bóng sâu quá. Alice nhẩm tính: muốn có mười chữ số bằng cách chia đôi thì phải làm chừng ba mươi bước. Mỗi bước ba phút, vị chi một tiếng rưỡi.

May là bác giữ cống có một cỗ máy đủ nhiều ô cửa. Bác kéo tấm chăn khỏi cái hộp đồng thứ hai ở góc nhà, cái to, giữ được mười hai chữ số. Máy này quay bằng tay quay như tay quay giếng nước, nên bác đích thân đứng quay.

## Đường cong không chỉ biết nói có hay không

"Hai cháu hỏi đường cong một câu," giáo sư Abel nói, "rồi chỉ nghe một nửa câu trả lời."

Ông muốn nói gì? Ở điểm giữa đầu tiên, tại 1,5, đường cong đã đáp 0,975. Phương pháp chia đôi chỉ giữ lại hai chữ "sâu quá" và vứt con số 0,975 đi. Nhưng đường cong đang cao hơn 0 những 0,975 thì còn phải xuống một quãng, mà ta lại biết được chỗ ấy dốc bao nhiêu. (Độ dốc của đường cong ở một chỗ chính là hệ số góc của tiếp tuyến trong sách giáo khoa.) Vế trái là $3d^2-d^3-2{,}4$. Đạo hàm của $d^2$ là $2d$, của $d^3$ là $3d^2$, nên gộp lại là $6d-3d^2$, và tại 1,5 đạo hàm bằng 2,25. Vậy hễ lùi sang trái một quãng ngắn thì độ cao giảm chừng 2,25 lần quãng ấy.

Nếu từ đây đường cong cứ đi thẳng, nó sẽ xuống tới 0 sau khi lùi sang trái

$$\frac{0{,}975}{2{,}25}\approx0{,}4333$$

tức là tại $1{,}5-0{,}4333=1{,}0667$. Đường thẳng chạm vào đường cong và có cùng độ dốc với đường cong ở đó gọi là **tiếp tuyến**. Với một đường thẳng, chỉ cần một phép chia là biết nó bằng 0 ở đâu, còn với đường cong của ta thì không có lối tắt nào như thế. Vậy ta đi xuống theo tiếp tuyến, rồi xem mình đến đâu.

![Hình 1. Đường cong và tiếp tuyến tại 1,5. Tiếp tuyến xuống tới 0 ở khoảng 1,0667. Đường cong xuống tới 0 ở bên phải chỗ ấy một chút.](figs/01-vi.svg)

Ta không đến đúng nghiệm, vì đường cong thì cong mà tiếp tuyến thì thẳng. Nhưng ta đã ở gần hơn trước, và ở chỗ mới lại làm y như thế: độ cao mới, độ dốc mới, tiếp tuyến mới. Đó là **phương pháp Newton**, còn gọi là phương pháp tiếp tuyến:

$$\text{chỗ mới}=\text{chỗ cũ}-\frac{\text{độ cao}}{\text{độ dốc}}$$

Độ cao là giá trị của vế trái, dưới 0 thì mang dấu trừ. Bác giữ cống quay máy, Oliver đọc to các ô cửa, Alice ghi.

| Lần trượt | Chỗ đứng | Độ cao ở đó | Độ dốc ở đó | Lùi lại |
|---:|---:|---:|---:|---:|
| 1 | 1,5 | 0,975 | 2,25 | 0,4333333333 |
| 2 | 1,0666666667 | −0,2002962963 | 2,9866666667 | −0,0670634921 |
| 3 | 1,1337301587 | −0,0012011213 | 2,9463487339 | −0,0004076643 |
| 4 | 1,1341378230 | −0,0000000667 | 2,9460211333 | −0,0000000227 |
| 5 | 1,1341378457 | 0,0000000000 | | |

Lùi −0,067 tức là tiến 0,067. Sau lần trượt đầu, hai bạn đứng quá về bên trái, nên lần thứ hai phải đi sang phải.

Lúc ấy là mười hai giờ kém sáu phút. Bốn lần trượt, mỗi lần ba phút, và cả mười chữ số đã hiện ra. Oliver gõ gõ vào vỏ đồng, vì cậu tưởng máy bị kẹt.

![Hình 2. Ba lần nhìn cùng một nghiệm, mỗi lần qua một kính mạnh hơn: khung thứ hai cho thấy một đoạn ngắn hơn khung thứ nhất 100 lần, khung thứ ba lại ngắn hơn khung thứ hai 20 000 lần. Các chấm là chỗ đứng sau lần trượt thứ nhất, thứ hai và thứ ba.](figs/02-vi.svg)

::: {.verse}
**Tấm ván**

| Đồi cong, đi bộ thì lâu,
| Tôi đem tấm ván bắc cầu trượt chơi.
| Lần đầu còn lệch chút thôi,
| Đặt thêm tấm nữa, gần nơi phải về.
| Lần ba sát rạt, hết chê,
| Xem đi xét lại, chẳng hề thấy sai.
:::

## Vì sao càng đi càng nhanh

Chia đôi thì mỗi lần sai số còn một nửa. Quy tắc trên tấm biển men thì mỗi lần còn chừng hai phần ba. Ở đây lại là chuyện khác. Hãy nhìn các sai số, khi độ sâu đã biết rồi và ta quay lại ghi:

| Chỗ đứng sau | Sai số, khoảng | Số chữ số 0 sau dấu phẩy |
|---|---:|---:|
| 1 lần trượt, 1,0667 | 0,067 | 1 |
| 2 lần trượt, 1,1337 | 0,00041 | 3 |
| 3 lần trượt, 1,1341378230 | 0,000000023 | 7 |

Lý do nằm ở cách đường cong rời khỏi tiếp tuyến. Tại chỗ chạm nhau, hai đường cao bằng nhau và dốc như nhau. Vì thế ở gần đó chúng hầu như không khác gì nhau, và khe hở giữa chúng mở ra rất chậm. Ví dụ đơn giản nhất là đường cong $y=x^2$ tại 0, ở đó tiếp tuyến là đường nằm ngang. Cách 0,1 thì đường cong cao hơn nó 0,01, cách 0,01 thì chỉ còn cao hơn 0,0001. Lại gần hơn mười lần thì khe hở hẹp đi một trăm lần. Khe hở lớn lên như bình phương khoảng cách, và với đường cong của ta cũng gần như thế.

Hãy thử với lần trượt thứ hai. Chỗ 1,0667 cách nghiệm 0,0675. Trên quãng ấy tiếp tuyến lên thêm $2{,}9867\cdot0{,}06747$, khoảng 0,2015. Nó bắt đầu ở độ cao −0,2003, nên đến nghiệm thì nó ở độ cao 0,0012, còn đường cong ở đó bằng 0. Đấy là khe hở, và nó bằng khoảng một phần tư của 0,0046, tức là của bình phương 0,0675. Tiếp tuyến dốc chừng 3, nên chỗ nó gặp 0 sai mất $0{,}0012:3$, tức là 0,0004. Trong bảng cũng ghi đúng như thế.

![Hình 3. Khe hở giữa đường cong và tiếp tuyến tại 1,5. Ở đây, khoảng cách còn một nửa thì khe hở còn chưa tới một phần ba, càng gần điểm chạm thì càng gần một phần tư.](figs/03-vi.svg)

Lần trượt nào cũng vậy. Sai số mới bằng bình phương sai số cũ, nhân với một số hầu như không đổi nữa khi ta đã ở gần. Ở đây số ấy khoảng 0,14. Thế nên sai số dưới một phần trăm thành sai số dưới một phần vạn, rồi thành sai số dưới một phần trăm triệu. Hai chữ số 0 sau dấu phẩy thành ít nhất bốn, bốn thành ít nhất tám. Cứ mỗi lần trượt, số chữ số đúng tăng gần gấp đôi.

Cũng vì thế mà người ngồi ở bậc cửa không phải chờ thêm một dòng thứ sáu. Lần cuối chỉ xê dịch 0,0000000227, còn phần chưa tới thì cỡ bình phương số ấy. Phần ấy nhỏ quá, ô cửa cuối cùng cũng không hiện tới.

## Oliver bắt đầu cẩn thận

Còn sáu phút. Oliver bảo con số nào tìm được hai lần thì đáng tin hơn, nên cậu sẽ tìm lại từ một phía khác. Mà lần này phải cẩn thận hơn. Lúc nãy hai bạn bắt đầu từ 1,5, khi bóng đã ngập ba phần tư chiều dày. Cậu thì sẽ bắt đầu từ chỗ bóng mới chạm nước, từ 0,1.

Tại 0,1 đường cong còn ở dưới 0 tới 2,371, và dốc 0,57. Vậy phải tiến lên $2{,}371:0{,}57$. Bác giữ cống quay máy, và trong các ô cửa hiện ra

$$4{,}2596491228$$

Quả bóng dày 2 đêximét. Theo con số của Oliver thì khi bóng nổi, đỉnh bóng nằm dưới mặt nước hơn 22 xentimét.

"Thế thì có nổi đâu," bác giữ cống nói. "Bác lạ gì loại ấy."

![Hình 4. Xuất phát từ 0,1. Ở đó đường cong gần như nằm ngang, nên tiếp tuyến đi rất xa mới tới 0. Quả bóng chỉ dày đến 2.](figs/04-vi.svg)

Máy chẳng quay sai chỗ nào. Gần 0, đường cong hầu như nằm ngang, mà đường gần như nằm ngang thì phải đi rất xa mới lên cao được một chút. Tại đúng số 0, độ dốc bằng 0. Tiếp tuyến ở đó nằm ngang, không bao giờ gặp độ cao 0, và quy tắc đòi chia cho 0. Tại 2 cũng y như vậy. Sai số mới chỉ cỡ bình phương sai số cũ khi độ dốc không quá gần 0 và chỗ xuất phát đã ở gần nghiệm. Bình phương một sai số lớn thì có khi còn lớn hơn.

Oliver bướng, nên buổi chiều bác giữ cống phải quay tiếp cho cậu. Các chỗ đứng lần lượt đi xuống rất có trật tự: 3,3850; 2,9007; 2,7011; 2,6625; 2,6611. Rồi dãy số đứng yên, và những chữ số cuối cũng đến nhanh như lúc trước. Cậu đã tìm được một nghiệm. Phương trình có ba nghiệm, và một nghiệm ở gần 2,6611. Phương trình không biết rằng trên đó làm gì có quả bóng nào. Lúc đầu ta đã nói "số nằm giữa 1 và 2", nhưng khi trượt thì chẳng ai nhớ đến câu ấy.

![Hình 5. Đường cong có ba nghiệm. Quả bóng chỉ biết phần từ 0 đến 2, và trong đó có một nghiệm.](figs/05-vi.svg)

## Leo thang trước, trượt sau

Vậy ta có một phương pháp chậm và một phương pháp nhanh. Phương pháp chậm giữ nghiệm giữa hai cây cọc, còn phương pháp nhanh thì có thể chạy lạc mất.

"Nhà bác có cái thang, lại có cái cầu trượt," bác giữ cống nói. "Bác có hỏi cái nào tốt hơn đâu."

Trước hết chia đôi, cho đến khi nghiệm bị nhốt trong một đoạn ngắn mà ở đó đường cong chỗ nào cũng dốc. Rồi mới trượt. Hôm thứ Ba, điểm giữa thứ mười là 1,1337890625. Từ đó trượt một lần được 1,1341378291, trượt lần nữa là đủ cả mười chữ số. Tính ra leo mười bậc thang và trượt hai lần. Nếu có lần trượt nào vẫn văng ra khỏi đoạn thì ta bỏ lần ấy đi và chia đôi thêm một bước.

Thế ngắn đến mức nào thì đủ ngắn? Với đường cong này thì nói được. Từ 0,77 đến 1,5, độ dốc không chỗ nào dưới 2,25, và đường cong chỉ cong ít thôi, nên sai số mới nhiều nhất bằng hai phần ba bình phương sai số cũ. Hai phần ba ấy từ đâu ra thì khung ở dưới sẽ cho biết. Xuất phát từ bất cứ đâu trong đoạn này, ta đều trượt tới quả bóng.

## Con đường đã đi

![Hình 6. Hai ngả đường từ cùng một phương trình. Xuất phát tốt và đường cong dốc thì tới nghiệm, chỗ gần nằm ngang thì đi lạc. Cái thang dẫn tới chỗ xuất phát tốt. Mũi tên đứt nét nói rằng nếu may thì không cần thang cũng tới được đó.](figs/06-vi.svg)

Trưa, chuông rung. Trên giấy là 1,134137846, một chữ số trước dấu phẩy và chín chữ số sau. Người đưa thư bỏ tờ giấy vào túi rồi lên đường. Con số 2,6611 thì Oliver giữ lại. Cậu bảo biết đâu ở nơi nào đó có quả bóng hợp với nó.

Lúc ấy Alice mới thấy lá thư còn mặt sau. Trưa Chủ nhật vừa rồi các vị bắt đầu tháo cạn cái hồ nhỏ, mặt sau viết. Từ một giờ đến hai giờ có bao nhiêu thùng nước chảy ra? Xin trả lời trước trưa mai. Trong giờ ấy bác giữ cống đã đo lưu lượng năm lần, và lần sau nào nước cũng chảy yếu hơn lần trước. Từ năm khoảnh khắc, làm sao có được cả một giờ?

## Bí mật toán học

> **Phương pháp Newton.** Với phương trình $f(x)=0$, chọn chỗ xuất phát $x_0$ rồi đặt
> $$x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)}$$
> chừng nào $f'(x_n)$ còn khác 0.
>
> **Sai số bị bình phương.** Cho $f(p)=0$, và gọi $I$ là đoạn gồm mọi điểm cách $p$ nhiều nhất $r$. Trên $I$, giả sử $f$ khả vi hai lần, $\lvert f'(x)\rvert\ge m>0$ và $\lvert f''(x)\rvert\le M$. Đặt $K=\dfrac{M}{2m}$. Nếu $x_0$ thuộc $I$ và $K\lvert x_0-p\rvert<1$ thì mọi $x_n$ đều ở lại trong $I$, dãy $x_n$ tiến đến $p$, và
> $$\lvert x_{n+1}-p\rvert\le K\,\lvert x_n-p\rvert^2$$

Cách đọc các ký hiệu: $x_n$ là chỗ đứng sau $n$ lần trượt. $f'$ là độ dốc, $f''$ là độ dốc của độ dốc, cho biết đường cong cong mạnh đến đâu. Trên $I$, độ dốc, không kể dấu, chỗ nào cũng ít nhất là $m$, còn $f''$, không kể dấu, nhiều nhất là $M$.

Bình phương từ đâu ra? Định lý Taylor ở Chương 9, viết cho điểm $x_n$ và đích $p$, nói rằng

$$0=f(p)=f(x_n)+f'(x_n)(p-x_n)+\frac{f''(c)}2(p-x_n)^2$$

với một số $c$ nào đó nằm giữa $x_n$ và $p$. Hai phần đầu là độ cao của tiếp tuyến tại $p$, phần cuối là khe hở. Chia cho $f'(x_n)$ rồi dùng quy tắc của phương pháp, ta còn lại

$$x_{n+1}-p=\frac{f''(c)}{2f'(x_n)}\,(x_n-p)^2$$

Phân số đứng trước có độ lớn nhiều nhất $K$. Nếu $K$ nhân với sai số cũ nhỏ hơn 1 thì sai số mới nhỏ hơn sai số cũ, nên chỗ đứng tiếp theo vẫn thuộc $I$.

Với quả bóng, lấy $r=0{,}366$. Khi đó $I$ đi từ khoảng 0,768 đến 1,5001. Trên đoạn ấy độ dốc $6d-3d^2$ ít nhất là 2,249, còn $6-6d$ có độ lớn nhiều nhất 3,001, nên $K<0{,}67$, và $K$ nhân với sai số đầu tiên nhỏ hơn 0,25.

Nếu ngay tại nghiệm mà độ dốc bằng 0 thì sai số không còn bị bình phương nữa. Với $(x-1)^2$, mỗi lần trượt chỉ làm sai số giảm một nửa, và phương pháp nhanh chẳng hơn gì cái thang.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phương pháp Newton | Tấm ván đặt lên sườn đồi | Tìm nghiệm, mỗi lần một phép chia |
| Độ cao chia độ dốc | Cao bao nhiêu, dốc bao nhiêu | Biết phải lùi lại bao xa |
| Sai số bị bình phương | Một chữ số 0, rồi ba, rồi bảy | Có nhiều chữ số sau vài lần trượt |
| Khe hở | Đường cong rời tấm ván rất chậm | Lý do có bình phương |
| Xuất phát tồi | Nước ngập quá đầu quả bóng | Xem độ dốc có gần 0 không |
| Nghiệm khác | Quả bóng chẳng ai có | Nói rõ mình tìm trong đoạn nào |
| Chia đôi trước, trượt sau | Cái thang và cái cầu trượt | Vừa chắc vừa nhanh |

## Thử nghĩ xem

1. Tìm $\sqrt2$ như một nghiệm của $x^2-2$. Xuất phát từ 1 và trượt hai lần, tính bằng phân số. Kết quả thứ hai cách 1,41421 bao nhiêu?
2. Xuất phát từ 0 với $x^3-2x+2$. Trượt mãi thì đi đến đâu?
3. Một sai số bằng 0,1, và mỗi sai số mới nhiều nhất bằng 2 lần bình phương sai số cũ. Sau ba lần trượt thì chắc chắn được điều gì?

::: {.answers}
**Lời giải.** 1. Tại 1, độ cao là $-1$, độ dốc là 2, nên chỗ tiếp theo là $\frac32$. Ở đó độ cao là $\frac14$, độ dốc là 3, nên ta lùi lại $\frac1{12}$ và đến $\frac{17}{12}$, khoảng 1,41667. Số ấy lớn hơn chừng 0,0025. 2. Tại 0, độ cao là 2, độ dốc là $-2$, nên ta đến 1. Tại 1, độ cao là 1, độ dốc là 1, nên ta về 0. Cứ thế đi qua đi lại mãi mà không gặp nghiệm nào. 3. Sau một lần, nhiều nhất $2\cdot0{,}01=0{,}02$. Sau hai lần, nhiều nhất $2\cdot0{,}0004=0{,}0008$. Sau ba lần, nhiều nhất $2\cdot0{,}00000064$, tức là 0,00000128.
:::

## Ghi chú lịch sử

**Mỗi lần làm, số chữ số gấp đôi.** Ngày 17 tháng 12 năm 1690, biên bản của Hội Hoàng gia ở London ghi rằng Joseph Raphson có một quy tắc giải phương trình, và mỗi lần thực hiện, quy tắc ấy làm số chữ số đã biết của nghiệm tăng gấp đôi. Chỉ lặp lại ba hay bốn lần, biên bản viết, ông đã có kết quả đúng đến 8 hoặc 10 chữ số. Cuốn sách của ông ra đời ngay năm đó. Newton đã viết ra cách làm của mình từ năm 1671, với ví dụ $x^3-2x-5=0$, nhưng mãi đến năm 1736 mới được in. Dạng ta học ngày nay, có độ dốc ở trong, là của Thomas Simpson, công bố năm 1740.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Joseph Raphson" và "Thomas Simpson", MacTutor History of Mathematics Archive, Đại học St Andrews.*
