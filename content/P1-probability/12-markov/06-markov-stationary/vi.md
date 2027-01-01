---
title: Những trọng số đứng yên
form: 2
quote: "Đám đông ở nhà ga của tôi lúc nào cũng đông y như nhau. Mà tôi chưa gặp lại đúng đám đông ấy bao giờ."
by: "Ông trưởng ga, vào mùa nghỉ lễ"
---

Thứ Hai, trời mưa từ sáng đến tối. Bà Murloda vừa kịp ghi "khu vườn" vào sổ thì mưa đã xóa mất dấu chân. Bà đặt năm cái đĩa nhỏ lên bàn dưới cửa sổ, khu vườn ở giữa, bốn nơi kia thành một vòng chung quanh. Bên cạnh, bà để một túi có bốn mươi hạt đậu.

"Hôm qua cháu muốn có những trọng số đứng yên," bà nói với Alice. "Mỗi hạt đậu là một phần bốn mươi con cọp. Cháu bày ra đi."

Một đĩa có mười hạt nghĩa là con cọp ở đó với xác suất $\frac{10}{40}$. Khi một đêm trôi qua, mỗi nhúm đậu được chia theo đúng cái bảng ở truyện 12.1. Khu vườn giữ lại một nửa số đậu và gửi cho mỗi nơi trong bốn nơi kia một phần tám. Mỗi đĩa còn lại gửi một phần ba cho khu vườn, một phần ba cho mỗi nơi kề bên trên vòng, và chẳng giữ lại gì.

Có thể bày đậu sao cho qua một đêm mỗi đĩa vẫn có đúng số hạt như trước không? Nếu có thì khu vườn phải có bao nhiêu hạt? Bạn hãy đoán.

## Mỗi đĩa tám hạt

Oliver đặt lên mỗi đĩa tám hạt. Cậu bảo có năm nơi, chia thế thì không ai kêu ca được. Rồi họ cho một đêm trôi qua. Khu vườn giữ lại $4$ hạt. Từ mỗi nơi trong bốn nơi kia, nó được một phần ba của $8$, tức là $\frac83$:

$$4+4\cdot\tfrac83=\tfrac{44}3\approx14{,}7$$

Đâu phải $8$. Phải có hạt bị cắt làm ba, và khu vườn có nhiều gần gấp đôi lúc trước. Bốn nơi kia gửi cho khu vườn một phần ba số đậu của mình, còn khu vườn chỉ gửi cho mỗi nơi một phần tám. Chừng nào các đĩa còn bằng nhau thì đậu vào vườn còn nhiều hơn đậu ra khỏi vườn.

## Hai chữ cái

"Vậy thì khu vườn phải có nhiều hơn từ đầu," Alice nói, "nhiều đến mức nó gửi đi đúng bằng số nó nhận về."

Cô viết $x$ cho số đậu trong khu vườn. Bốn đĩa kia có vai trò như nhau trong quy tắc, nên cô cho chúng cùng một số $y$. Sau một đêm, khu vườn mất nửa $x$, và nhận về bốn lần một phần ba $y$. Muốn nhúm đậu của nó đứng yên thì hai số ấy phải bằng nhau:

$$\tfrac12x=4\cdot\tfrac13y$$

Từ đó $x=\frac83y$. Với $y=3$ ta được $x=8$, tất cả là $8+4\cdot3=20$ hạt. Họ có bốn mươi hạt, nên mọi số được gấp đôi: $16$ hạt ở khu vườn và $6$ hạt ở mỗi đĩa còn lại.

Lần này không phải cắt hạt nào. Bảng sau cho biết sau một đêm đậu của mỗi đĩa đi đâu:

| từ / đến | khu vườn | quán trà | gác diều | vườn quả | bến phà |
|---|:---:|:---:|:---:|:---:|:---:|
| khu vườn, 16 | 8 | 2 | 2 | 2 | 2 |
| quán trà, 6 | 2 | 0 | 2 | 0 | 2 |
| gác diều, 6 | 2 | 2 | 0 | 2 | 0 |
| vườn quả, 6 | 2 | 0 | 2 | 0 | 2 |
| bến phà, 6 | 2 | 2 | 0 | 2 | 0 |
| **tổng** | **16** | **6** | **6** | **6** | **6** |

Hãy nhìn dòng cuối. Đĩa nào cũng có số hạt như trước. Vậy mà trên bàn chẳng yên chút nào: tám hạt ở lại khu vườn, còn 32 hạt kia đều đổi chỗ.

![Hình 1. Một đêm với 16, 6, 6, 6 và 6 hạt đậu. Mỗi mũi tên là hai hạt đi, còn tám hạt ở lại khu vườn.](figs/01-vi.svg)

Vậy khu vườn có trọng số $\frac{16}{40}=\frac25$, còn mỗi nơi khác có $\frac6{40}=\frac3{20}$. Số $\frac25$ chính là $0{,}4$ mà cái bảng ở truyện 12.2 đã tới rất gần sau bốn đêm. Nếu ta không biết con cọp ở đâu và cho năm nơi những trọng số này, thì ngày mai ta lại có đúng những trọng số ấy, ngày kia cũng thế. Một bộ trọng số có tổng bằng $1$ là một phân phối, như ở Chương 3. Nếu một đêm không làm nó thay đổi thì nó gọi là **phân phối dừng**.

Con cọp thì không vì thế mà đứng lại. Nó vẫn đi. Chỉ những gì ta nói được về nó là không đổi.

## Con số của bữa sáng

Alice nhìn số $\frac25$ hồi lâu. Rồi cô giở sổ tay về trang của hôm thứ Năm. Trong đó ghi rằng từ bữa sáng này trong vườn đến bữa sáng sau trung bình mất $\frac52$ đêm.

"Vẫn là con số ấy, mà lộn ngược đầu!" Oliver reo.

Có phải tình cờ không? Hãy cho các hạt đậu đi từng hạt một, mỗi hạt có đồng xu và xúc xắc riêng. Khi ấy các số trong bảng chỉ đúng về trung bình, mà ta cũng chỉ cần số trung bình. Mỗi khi một hạt nằm ở khu vườn, một chuyến đi mới của nó bắt đầu. Chuyến đi kết thúc khi hạt ấy lại nằm ở khu vườn. Hạt nào ở lại qua đêm thì có một chuyến đi dài một đêm. Trung bình mỗi tối có 16 chuyến đi bắt đầu.

Bây giờ hãy nghĩ đến một nhà trọ, mỗi ngày có 16 người khách đến và trung bình mỗi người ở $\frac52$ ngày. Trong nhà có bao nhiêu khách? $16\cdot\frac52=40$. Vì người ở bốn ngày thì có mặt trong nhà bốn tối, nên số khách đến trong một ngày góp vào nhà tất cả $16\cdot\frac52$ tối ở trọ, và ngày nào cũng góp chừng ấy. Với đậu cũng vậy. Gọi $m$ là độ dài trung bình của một chuyến đi. Khi đó trung bình mỗi tối có $16\cdot m$ hạt đang dở một chuyến đi. Mà hạt nào thì lúc nào cũng đang dở một chuyến: nó chắc chắn có ngày về lại khu vườn, và ở đó chuyến sau bắt đầu ngay. Số ấy vì thế là cả 40 hạt:

$$16\cdot m=40,\qquad m=\tfrac{40}{16}=\tfrac52$$

Thời gian trở lại trung bình bằng $1$ chia cho trọng số. Với quán trà, mỗi tối có 6 chuyến đi bắt đầu, nên thời gian trung bình là $\frac{40}6=\frac{20}3\approx6{,}67$ đêm. Chẳng ai phải viết một phương trình bốn ẩn cho chuyện này.

![Hình 2. Nhà trọ. Mỗi ngày mười sáu người khách đến, trung bình mỗi người ở hai ngày rưỡi.](figs/02-vi.svg)

Họ mở cuốn sổ, với 1201 buổi sáng cho đến thứ Hai tuần trước. Với mỗi nơi, họ lấy số đêm từ dấu chân đầu tiên đến dấu chân cuối cùng ở đó, rồi chia cho số lần trở lại.

| Nơi | trọng số | 1 chia cho trọng số | trở lại trung bình trong sổ |
|---|:---:|:---:|:---:|
| khu vườn | 2/5 | 2,50 | 2,55 |
| quán trà | 3/20 | 6,67 | 6,34 |
| gác diều | 3/20 | 6,67 | 6,67 |
| vườn quả | 3/20 | 6,67 | 7,06 |
| bến phà | 3/20 | 6,67 | 6,19 |

![Hình 3. Thời gian trở lại trung bình trong sổ, đặt cạnh 5/2 và 20/3 của những hạt đậu.](figs/03-vi.svg)

## Hạt đậu thứ bốn mươi

Lúc Oliver bỏ đậu vào túi thì chỉ còn 39 hạt. Hạt thứ bốn mươi nằm dưới gầm bàn.

Cậu bảo chỉ là rủi tay. Alice hỏi, nếu đêm nào cũng có một phần nhỏ số đậu rơi xuống như thế thì sẽ ra sao. Từ sàn nhà không có đường nào trở lên bàn. Khi ấy sàn nhà là một nơi không bao giờ rời được, giống như cái bánh trên bàn cờ của Oliver, và trọng số đứng yên chỉ có một bộ: tất cả ở sàn nhà. Cuối cùng mọi hạt đậu đều ở dưới đó.

Có phải lúc nào cũng có những trọng số như vậy, và chỉ có một bộ? Họ thử với những cuộc đi khác của mấy ngày qua.

| Cuộc đi | Những trọng số đứng yên |
|---|---|
| năm nơi của con cọp | chỉ có $\frac25,\frac3{20},\frac3{20},\frac3{20},\frac3{20}$ |
| bàn cờ của Oliver | tất cả ở cái bánh; hoặc $\frac13$ ở ao và $\frac23$ ở thuyền; hoặc pha trộn hai bộ ấy |
| con phố vô tận của con bướm | không có bộ nào |

Trên bàn cờ có hai lớp không bao giờ rời được, và mỗi lớp có trọng số riêng. Ở dưới nước, mỗi lần cả ao dồn lên thuyền, còn thuyền chỉ trút một nửa xuống ao. Muốn đứng yên thì ao phải bằng nửa thuyền, tức là $\frac13$ và $\frac23$. Trên con phố, mỗi ngọn đèn nhận một nửa từ ngọn bên trái và một nửa từ ngọn bên phải. Trọng số của nó vì thế nằm chính giữa hai trọng số kề bên, nên cứ qua một ngọn đèn thì trọng số lại tăng thêm một lượng như nhau. Nếu lượng ấy khác $0$ thì về một phía các trọng số sẽ tụt xuống dưới $0$. Nếu lượng ấy bằng $0$ thì mọi ngọn đèn có cùng một trọng số. Trọng số chung đó bằng $0$ thì tổng là $0$, lớn hơn $0$ thì tổng là vô hạn, trong khi tổng phải là $1$.

Nếu một cuộc đi có hữu hạn nơi và từ nơi nào cũng tới được mọi nơi khác thì có đúng một bộ trọng số như thế. Cuốn giáo trình chứng minh điều này, cũng bằng những chuyến đi như của các hạt đậu.

![Hình 4. Trên bàn cờ, hai lớp có trọng số đứng yên. Trên con phố thì không có trọng số nào khớp.](figs/04-vi.svg)

## Con đường đã đi

![Hình 5. Từ tám hạt đậu trên mỗi đĩa đến một thời gian.](figs/05-vi.svg)

Còn con cọp thiếc, con cọp cứ lăn sang trái hoặc sang phải trên vòng bốn cánh cửa. Mỗi cửa mười hạt thì mãi vẫn mười hạt, vì cửa nào cũng nhận một nửa từ hai bên. Nhưng Alice đặt cả bốn mươi hạt ở quán trà. Sau một đêm có 20 hạt ở gác diều và 20 hạt ở bến phà, sau hai đêm có 20 hạt ở quán trà và 20 hạt ở vườn quả, rồi cứ qua qua lại lại như thế. Những trọng số đứng yên thì có, nhưng số đậu này không bao giờ tới được đó.

::: {.verse}
**Bốn mươi hạt đậu**

| Mỗi nơi tám hạt chia đều,
| qua đêm vườn đã hóa nhiều hơn xưa.
| Vườn mười sáu hạt thì vừa,
| mỗi nơi sáu hạt, đậu chưa chịu ngồi.
|
| Ba mươi hai hạt đổi ngôi,
| đĩa nào cũng đủ, không vơi không đầy.
| Chỉ riêng một hạt lạc bầy
| nằm im dưới đất, đợi tay ai tìm.
:::

Thế là Alice làm lại như vậy với con cọp thật. Dấu chân cuối cùng ở khu vườn, nên cô đặt cả bốn mươi hạt ở đó rồi cho từng đêm trôi qua. Khu vườn có $40$ hạt, rồi $20$, rồi $16\frac23$, và sau ba đêm là $16\frac19$. Trông có vẻ ổn. Nhưng con cọp thiếc đã khiến cô phải cẩn thận.

![Hình 6. Số hạt đậu ở khu vườn, đêm này qua đêm khác, nếu cả bốn mươi hạt xuất phát từ đó.](figs/06-vi.svg)

Buổi tối, bà Murloda nấu chỗ đậu ấy, cả bốn mươi hạt trong một nồi.

::: {.verse}
**Mưa bên tháp cồng**

| Mưa từ sáng sớm rơi hoài,
| rơi trên mái ngói, rơi ngoài bậc thang.
| Giọt vừa theo máng chảy ngang,
| giọt sau đã xuống, vội vàng thế chân.
|
| Vũng kia chẳng cạn, chẳng dâng,
| đến bao nhiêu nước thì ngần ấy đi.
| Trong nhà nồi đậu thầm thì,
| vung kêu lách cách, chờ khi đậu mềm.
:::

Lúc bà tắt đèn thì mưa đã tạnh. Bây giờ có cái gì trắng trắng từ dưới sông dâng lên, chầm chậm, và phủ lên các ngọn đèn, hết ngọn này đến ngọn khác. Bà Murloda đã ghi sổ hơn ba năm, mà trong sổ chưa có màn sương nào như thế. Nếu ngày mai không ai nhìn thấy dấu chân, thì việc hôm nay con cọp ở khu vườn còn có ý nghĩa trong bao lâu?

## Bí mật toán học

> Các trọng số $\pi(i)\ge0$ có tổng bằng $1$ là một **phân phối dừng** của xích có bảng $P$ nếu một đêm không làm chúng thay đổi:
>
> $$\sum_i\pi(i)\,P(i,j)=\pi(j)\quad\text{với mỗi nơi }j.$$
>
> Viết gọn: $\pi P=\pi$.
>
> **Tồn tại và duy nhất.** Một xích có hữu hạn trạng thái, trong đó từ trạng thái nào cũng tới được mọi trạng thái khác, có đúng một phân phối dừng. Trong đó $\pi(k)>0$ với mọi trạng thái $k$.
>
> **Công thức Kac.** Gọi $m_k$ là thời gian trung bình cho đến lần đầu trở lại $k$, khi xuất phát từ $k$. Khi đó
>
> $$\pi(k)=\frac1{m_k}.$$

Cách đọc các ký hiệu: chữ Hy Lạp $\pi$ (đọc là "pi") ở đây là một hàng trọng số, không liên quan gì đến hình tròn. $\pi(j)$ là trọng số của nơi $j$. Tổng này cộng tất cả những gì từ các nơi $i$ đi đến $j$. $\pi P$ là hàng $\pi$ nhân với cái bảng, như ở truyện 12.2.

Khi có vô hạn nơi và từ nơi nào cũng tới được mọi nơi khác, phân phối dừng tồn tại khi và chỉ khi các nơi là hồi quy dương (truyện 12.5). Điều này ta lấy từ cuốn giáo trình mà không chứng minh. Con bướm trên con phố chắc chắn trở lại, nhưng thời gian trung bình của nó là vô hạn, và một chia cho vô hạn thì chẳng còn lại gì để làm trọng số.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Phân phối dừng | 16, 6, 6, 6, 6 hạt đậu, trước cũng như sau một đêm | Nói được gì khi không biết dấu chân nào |
| Vào bằng ra | Một nửa của $x$ đi, bốn lần một phần ba của $y$ đến | Tìm ra các trọng số |
| 1 chia cho trọng số | Mỗi ngày 16 người khách, trong nhà có 40 người | Tính thời gian trở lại trung bình |
| Không có bộ nào, hoặc có nhiều bộ | Con phố và bàn cờ | Nhắc ta xem các lớp trước đã |
| Có mà chưa chắc tới được | Con cọp thiếc với mọi hạt đậu ở một cánh cửa | Câu hỏi cho truyện 12.7 |

## Thử nghĩ xem

1. Một ngọn đèn đang sáng hoặc đang tắt. Nếu tối nay sáng thì tối mai nó tắt với xác suất $\frac14$. Nếu tối nay tắt thì tối mai nó sáng với xác suất $\frac12$. Những trọng số nào đứng yên? Từ một tối có đèn đến tối có đèn kế tiếp trung bình mất bao lâu?
2. Hãy chia $41$ hạt đậu vào năm đĩa sao cho chúng đứng yên. Có phải cắt hạt nào không? Các trọng số là bao nhiêu?
3. Một cuộc đi có bốn nơi, và trong bảng của nó, mỗi hàng cũng như mỗi cột đều có tổng bằng $1$. Bộ trọng số nào chắc chắn đứng yên?

::: {.answers}
**Lời giải.** 1. Gọi $x$ là trọng số của "sáng", $y$ là trọng số của "tắt". Hai luồng vào và ra phải bằng nhau: $\frac14x=\frac12y$, nên $x=2y$. Vì tổng bằng $1$ nên $x=\frac23$ và $y=\frac13$. Từ tối sáng này đến tối sáng sau trung bình là $1:\frac23=\frac32$ tối. 2. Khu vườn được $\frac25\cdot41=16{,}4$ hạt, mỗi đĩa khác được $\frac3{20}\cdot41=6{,}15$ hạt. Vậy phải cắt, nhưng các trọng số vẫn như trước, vì chúng không phụ thuộc vào số hạt đậu. 3. Các trọng số bằng nhau, mỗi nơi $\frac14$. Khi đó nơi $j$ nhận được $\frac14$ nhân với tổng cột của nó, tức là $\frac14\cdot1$.
:::

## Ghi chú lịch sử

**Mỗi kết quả một dòng tít.** Mark Kac sinh ở vùng đất nay thuộc Ukraina và học ở Lwów. Năm 1937 ông xin một học bổng của Đại học Johns Hopkins ở Mỹ và không được. Một năm sau thì ông được, và vì chiến tranh nên ông ở lại đó. Về sau ông kể rằng lần bị từ chối đầu tiên đã cứu mạng mình. Năm 1947 ông đăng bài "On the notion of recurrence in discrete stochastic processes", nối trọng số của một tập hợp với thời gian trở lại trung bình. Ông cũng là người hỏi: "Có thể nghe ra hình dạng của một cái trống không?", và thừa nhận rằng mình thích một dòng tít hay.

*Nguồn: MacTutor, "Mark Kac". M. Kac, Bulletin of the American Mathematical Society 53 (1947), 1002-1010.*

**Trọng số không cần may rủi.** Năm 1907 Oskar Perron đăng một bài báo về những bảng số mà mọi số đều dương. Ông không nghĩ đến du động ngẫu nhiên. Với cái bảng hai đêm của con cọp, không có số $0$ nào, định lý của ông cho ngay những trọng số đứng yên. Perron yêu núi. Ông đã leo ngọn Totenkirchl hơn hai mươi lần, lần cuối cùng khi ông 74 tuổi.

*Nguồn: MacTutor, "Oskar Perron". O. Perron, "Zur Theorie der Matrices", Mathematische Annalen 64 (1907), 248-263.*
