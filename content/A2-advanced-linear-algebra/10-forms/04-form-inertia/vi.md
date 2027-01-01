---
title: Đếm những dấu cộng
form: 2
quote: "Tôi với ông ấy chưa gặp nhau bao giờ. Chỉ biết là ông ấy hay quên đậy nắp hộp keo."
by: "Bà thợ lát nền, nói về người làm ca đêm"
---

Hộp keo lại khô cứng, còn trên nền thì có một dòng phấn chẳng ai nhờ viết. Cái nền này bà thợ thuộc lòng: tại $(x;\ y)$ nó cao $x^2+4xy+y^2$, và chính bà đã ghép nó từ hai tấm tôn, $(x+2y)^2$ và $-3y^2$. Dòng phấn lại nói khác:

$$\tfrac32(x+y)^2-\tfrac12(x-y)^2.$$

"Mở ngoặc ra xem nào," Alice bảo. Bình phương thứ nhất cho $\frac32$ phần $x^2$, $\frac32$ phần $y^2$ và $3xy$. Bình phương thứ hai lấy bớt của mỗi bên $\frac12$ và thêm vào một $xy$ nữa. Gộp lại là $x^2+4xy+y^2$. Người thợ ca đêm đúng. Mà bà thợ ca ngày cũng đúng.

| | Ca ngày | Ca đêm |
|---|---|---|
| Hai cây thước | (1; 0) và (-2; 1) | (1/2; 1/2) và (1/2; -1/2) |
| Số chỉ của từng cây | 1 và -3 | 3/2 và -1/2 |
| Hai cây với nhau | 0 | 0 |
| Tích hai số chỉ | -3 | -3/4 |

Oliver coi đây là tin mừng. Người uốn tôn lấy hai đồng cho mỗi tấm uốn lên và năm đồng cho mỗi tấm uốn xuống, vì muốn uốn xuống thì phải trèo hẳn lên bàn. Hai người đã ra số khác nhau thì người thứ ba biết đâu còn ra số tốt hơn. Sao lại không thể có hai tấm cùng uốn lên? Cậu gọt bút chì, ngồi xuống tìm thước.

## Con số chẳng của riêng ai

Các con số ấy tự do đến đâu? Lấy một cây thước của bà thợ rồi kéo dài gấp đôi. Số chỉ của nó tăng gấp bốn, vì nó nằm dưới cả hai chân. Cây thước dài gấp $t$ lần thì số chỉ được nhân với $t^2$. Vậy từ $1$ và $-3$ có thể ra $4$ và $-3$, hay $1$ và $-300$.

Dùng số thực thì còn dọn được gọn hơn nữa. Cây thước cho số $d\neq0$ đem chia cho $\sqrt{|d|}$ thì chỉ còn cho $1$ hoặc $-1$. Vậy với số thực, máy đo đối xứng nào cũng có những cây thước trực giao đối với nó và chỉ cho $1$, $-1$ hoặc $0$. Mọi chuyện to nhỏ đã biến mất. Nhưng $t^2$ không bao giờ âm, nên làm theo cách này chưa dấu trừ nào hóa thành dấu cộng cả.

"Theo cách này thôi nhé," Oliver nói, rồi lại cắm cúi tìm.

## Vì sao cậu sẽ không tìm ra

Cứ cho là cậu có hai cây thước $\mathbf r_1$ và $\mathbf r_2$ cùng cho số dương, còn với nhau thì cho $0$. Mũi tên nào trong mặt phẳng cũng là $a\mathbf r_1+b\mathbf r_2$, và số chỉ của nó là

$$a^2B(\mathbf r_1,\mathbf r_1)+b^2B(\mathbf r_2,\mathbf r_2).$$

Hai bình phương mang hai dấu cộng: trừ vector 0 ra, mũi tên nào cũng phải cho số dương. Thế mà trên cái nền này mũi tên $(-2;\ 1)$ cho $-3$. Ban ngày nó cho $-3$, ban đêm nó cũng cho $-3$. Vậy không hề có hai cây thước như thế, dù hôm nay hay một trăm năm nữa. Alice nhẹ nhàng rút cây bút chì khỏi tay cậu.

Hai dấu trừ cũng không được, vì $(1;\ 0)$ cho $1$. Chỉ còn lại một dấu cộng và một dấu trừ.

![Hình 1. Cái nền nhìn từ trên xuống. Ở phần tô màu độ cao dương, ở phần trắng độ cao âm. Đôi thước nào cũng có mỗi phần một cây.](figs/01-vi.svg)

## Trong không gian thì phải đếm chiều

Trong mặt phẳng, một mũi tên là đủ. Không gian rộng hơn nên dễ sinh nghi ngờ hơn. Lấy máy đo có số chỉ $x^2+y^2-z^2$, hai cộng một trừ. Biết đâu có người khéo tay hơn được một cộng hai trừ?

Hai cây thước mang dấu cộng căng ra một mặt phẳng, và trong mặt phẳng ấy mũi tên nào khác vector 0 cũng cho số dương. Ở đây đó là mặt $z=0$. Người khéo tay kia có hai cây thước mang dấu trừ, chúng cũng căng ra một mặt phẳng, trong đó mũi tên nào khác vector 0 cũng cho số âm. Nhưng trong không gian của ta, hai mặt phẳng đi qua điểm 0 bao giờ cũng có chung một đường thẳng. Mũi tên nằm trên đường ấy sẽ phải cho số vừa dương vừa âm. Chẳng mặt số nào chỉ được như thế.

![Hình 2. Các mũi tên nằm trong nón đôi cho số âm. Mặt phẳng z = 0 chỉ gặp nón ở điểm 0, còn mặt phẳng nào khác đi qua 0 cũng cắt mặt z = 0 theo một đường thẳng.](figs/02-vi.svg)

Với $n$ chiều thì cũng vậy. Giả sử người này có $p$ cây thước mang dấu cộng, người kia có $p'$ cây. Những cây thước cộng của người này sinh ra một không gian $p$ chiều, trong đó mọi mũi tên khác vector 0 đều cho số dương. Những cây thước trừ và thước $0$ của người kia sinh ra một không gian $n-p'$ chiều, trong đó không mũi tên nào cho số dương. Vậy hai không gian ấy chỉ có chung vector 0. Theo cách đếm chiều ở Chương 1, phải có đủ chỗ cho cả hai:

$$p+(n-p')\le n,\qquad\text{suy ra}\qquad p\le p'.$$

Bây giờ hai người đổi vai, ta được $p'\le p$. Số dấu cộng bằng nhau! Với dấu trừ cũng lý luận y như thế, còn lại bao nhiêu là các số $0$.

Đây là **luật quán tính**. Người tìm ra nó chọn chữ ấy vì các dấu cứ ở yên như cũ, giống chiếc xe đẩy không ai động vào. Ba con số $(n_+;\ n_-;\ n_0)$ đếm dấu cộng, dấu trừ và số $0$ gọi là **ký số** của dạng. Ký số của cái nền này là $(1;\ 1;\ 0)$.

::: {.verse}
**Ca ngày, ca đêm**

| Ngày tôi dọn, tối ông qua,
| Chưa hề gặp mặt, chỉ là phấn thôi.
| Số ông nào giống số tôi:
| Khi to khi nhỏ, chẳng đôi nào vừa.
| Thế mà đếm dấu, lạ chưa:
| Hai bên dấu cộng có thừa ai đâu.
| Đổi thêm trăm cặp thước sau,
| Cộng đâu còn đó, trừ đâu vẫn còn.
:::

## Sáu loại nền

Có những cây thước chỉ cho $1$, $-1$ và $0$ rồi thì phân loại được tất cả. Hai dạng toàn phương trên số thực tương đương với nhau khi và chỉ khi chúng có cùng ký số. Trong mặt phẳng, như vậy là sáu loại. Trong không gian là mười loại.

![Hình 3. Sáu loại dạng toàn phương trong mặt phẳng, kèm ký số.](figs/03-vi.svg)

Cách đếm này là của riêng số thực. Với số phức, $i\mathbf r$ cho số đối của số mà $\mathbf r$ cho, nên chỉ còn hạng là đáng tin. Với phân số thì không phải lúc nào cũng rút được cây thước cho đến khi nó chỉ $1$, như ta đã thấy ở cái đinh có độ cao $3$.

## Ba cách đếm

Muốn biết dấu thì cứ phải dọn hết số hạng chéo sao? Không, có hai lối tắt.

Lối thứ nhất dùng trị riêng. Với những cây thước dài $1$ và vuông góc với nhau, máy chuyển và máy đo theo cùng một luật, nên ta được phép tạm đọc tấm biển như của máy chuyển. Theo định lý phổ, có những cây thước như thế làm từ vector riêng, và số chỉ của chúng chính là trị riêng. Với $\begin{pmatrix}1&2\\2&1\end{pmatrix}$, các trị riêng là $3$ và $-1$. Một cộng, một trừ. Người thợ ca đêm đã đặt thước theo đúng hai hướng ấy.

Lối thứ hai dùng các góc của tấm biển. Viết số $1$, rồi định thức của góc trên cùng bên trái, rồi định thức của hai hàng hai cột đầu, và tiếp tục như vậy cho đến cả tấm biển. Nếu trong dãy không có số $0$ thì mỗi lần đổi dấu ứng với một dấu trừ.

![Hình 4. Các góc của ba tấm biển và định thức của chúng. Ở dãy thứ ba có số 0, và dãy ấy không cho câu trả lời.](figs/04-vi.svg)

| Tấm biển | Các bình phương | Các trị riêng | Các góc |
|---|---|---|---|
| $\begin{pmatrix}1&2\\2&1\end{pmatrix}$ | $1;\ -3$ | $3;\ -1$ | $1;\ 1;\ -3$, đổi dấu một lần |
| $\begin{pmatrix}2&1&0\\1&2&1\\0&1&2\end{pmatrix}$ | $2;\ \frac32;\ \frac43$ | $2$ và $2\pm\sqrt2$ | $1;\ 2;\ 3;\ 4$, không đổi dấu |
| tấm biển ba hàng ở chuyện thứ hai | $1;\ -3;\ \frac13$ | một âm, hai dương | $1;\ 1;\ 0;\ -1$, không trả lời |

Vì sao nhìn góc mà biết được? Dọn từ trên xuống thì định thức của các góc không thay đổi, nên hệ số của mỗi bình phương bằng một góc chia cho góc ngay trước đó. Với tấm biển thứ hai, đó là $\frac21$, $\frac32$ và $\frac43$. Góc nào bằng $0$ thì phải chia cho $0$, nên ở đó đành đếm bằng cách khác.

## Khi dấu cộng hóa dấu trừ

Hay là ta uốn chính tấm biển? Lấy $x^2+2axy+y^2$ rồi vặn $a$ tăng dần từ $0$. Định thức là $1-a^2$. Lúc đầu có hai dấu cộng. Đến $a=1$ thì được $(x+y)^2$, một dấu cộng và một số $0$. Qua khỏi đó thì một cộng, một trừ.

![Hình 5. Cái nền khi a = 1/2, a = 1 và a = 2. Dấu cộng muốn thành dấu trừ thì phải đi qua số 0.](figs/05-vi.svg)

Dấu không biết nhảy cóc. Nếu tấm biển thay đổi từ từ mà định thức không lúc nào bằng $0$ thì không trị riêng nào đi qua số $0$, và ký số giữ nguyên.

Đến Số Tám cũng phải theo luật này. Đó là cỗ máy già ở đáy Xưởng Tối, chưa ai nhìn thấy nó từ bên ngoài. Nó có tám mặt số, và mỗi nhịp nó biến tám con số $\mathbf v$ thành tám con số $T\mathbf v$. Giáo sư lấy máy đo của tích vô hướng, đặt $\mathbf v$ dưới chân trái và $T\mathbf v$ dưới chân phải. Kim chỉ $v_2(v_1+v_3)-v_8^2$, và ký số của dạng này là $(1;\ 2;\ 5)$. Riêng các mặt số 5 và 6 thì quay một góc vuông, mà mũi tên quay một góc vuông thì cho $0$ với chính mũi tên lúc trước.

Có một máy đo mà tất cả chúng ta đang sống ở trong. Các nhà vật lý ghép thời gian $t$ với ba khoảng cách rồi đọc $t^2-x^2-y^2-z^2$, khi đơn vị được chọn sao cho trong một đơn vị thời gian ánh sáng đi được một đơn vị chiều dài. Hành khách trên con tàu chạy nhanh dùng những cây thước khác với người đứng ở sân ga, nên đo ra thời gian khác và khoảng cách khác. Nhưng số chỉ thì hai bên như nhau, và ký số cũng thế: một dấu cộng cho thời gian, ba dấu trừ cho không gian.

## Con đường đã đi

![Hình 6. Từ hai dòng tính bằng phấn đến ba con số không phụ thuộc vào thước.](figs/06-vi.svg)

Oliver trả bảy đồng, hai đồng cho dấu cộng, năm đồng cho dấu trừ. Bà thợ viết xuống dưới dòng phấn: "Đồng ý. Một cộng, một trừ. Ông làm ơn đậy nắp keo giúp."

Sáng hôm sau, nắp hộp keo đã đậy. Bên cạnh có một viên bi và bản vẽ một cái nền không ghép từ những bình phương như mọi khi: $x^4-2x^2+y^2$. "Có ba chỗ viên bi đứng yên được," mẩu giấy viết. "Nhưng nó có chịu đứng không?" Một cái nền như vậy thì lấy đâu ra dấu cộng với dấu trừ mà đếm?

## Bí mật toán học

> **Luật quán tính Sylvester:** cho $B$ là dạng song tuyến tính đối xứng trên một không gian vector thực có số chiều hữu hạn $n$. Trong mọi cơ sở trực giao đối với $B$, số các vector cơ sở có $B(\mathbf r,\mathbf r)>0$, có $B(\mathbf r,\mathbf r)<0$ và có $B(\mathbf r,\mathbf r)=0$, ký hiệu là $n_+$, $n_-$ và $n_0$, luôn như nhau.
>
> **Ký số:** $(n_+;\ n_-;\ n_0)$. Hạng bằng $n_++n_-$. Hai dạng toàn phương thực trên hai không gian $n$ chiều tương đương khi và chỉ khi có cùng ký số.
>
> **Trị riêng:** với ma trận đối xứng thực $A$, ký số đếm các trị riêng dương, âm và bằng $0$, mỗi trị riêng đếm đủ số lần nó xuất hiện.
>
> **Định thức con chính góc trái:** nếu $D_1,\dots,D_n$ đều khác $0$ thì $n_-$ là số lần đổi dấu trong dãy $1,D_1,\dots,D_n$.

$n_+$ còn là số chiều lớn nhất của một không gian con mà trên đó dạng cho số dương với mọi vector khác vector 0. Trong câu này không có cây thước nào, và đó chính là lý do sâu xa của luật. Nếu tất cả đều là dấu cộng, tức là $n_+=n$, thì dạng ấy gọi là xác định dương.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chỉ có dấu là chung | Sổ ca ngày và sổ ca đêm | So hai cách dọn với nhau |
| Cách chứng minh | Hai mặt phẳng trong không gian có chung một đường | Hiểu vì sao không thước nào làm khá hơn |
| Ký số | Ba con số trên một cái thẻ | Phân loại mọi dạng toàn phương thực |
| Định thức các góc | Số $1$, góc nhỏ, góc lớn hơn, cả tấm biển | Đếm nhanh dấu trừ, nếu không gặp số $0$ |
| Đi qua số $0$ | $a=1$, lòng máng nằm giữa cái bát và cái yên | Biết dấu có thể thay đổi ở đâu |

## Thử nghĩ xem

1. Ký số của $xy$ là gì? Của $x^2+6xy+9y^2$ là gì?
2. Một tấm biển hai hàng có định thức âm. Ký số của nó là gì? Nếu định thức dương thì đã đủ để biết ký số chưa?
3. Trong không gian $5$ chiều có hai không gian con $3$ chiều. Có thể nào dạng cho số dương với mọi mũi tên khác vector 0 của không gian này, và cho số âm với mọi mũi tên khác vector 0 của không gian kia không?

::: {.answers}
**Lời giải.** 1. $xy=\frac14(x+y)^2-\frac14(x-y)^2$ có ký số $(1;\ 1;\ 0)$, còn $(x+3y)^2$ có ký số $(1;\ 0;\ 1)$. 2. Định thức bằng tích hai trị riêng, nên khi định thức âm thì có một trị riêng dương và một trị riêng âm, ký số là $(1;\ 1;\ 0)$. Định thức dương thì còn hai khả năng, $(2;\ 0;\ 0)$ và $(0;\ 2;\ 0)$, phải nhìn thêm góc thứ nhất mới phân biệt được. 3. Không. Vì $3+3>5$ nên hai không gian con có chung một mũi tên khác vector 0, và nó sẽ phải cho số vừa dương vừa âm.
:::

## Ghi chú lịch sử

**Luật của một người làm bảo hiểm.** James Joseph Sylvester làm việc cho một công ty bảo hiểm nhân thọ ở London và dạy thêm môn toán, trong số học trò có Florence Nightingale. Sau đó ông học luật, và ở khu tòa án ông gặp Arthur Cayley, người đến đó cũng vì lẽ ấy. Hai người vừa đi dạo quanh các tòa án vừa nói chuyện toán, và một phần không nhỏ của lý thuyết ma trận đã ra đời từ những câu chuyện như thế. Năm 1852 Sylvester công bố định lý về các dấu cộng và dấu trừ, rồi đặt tên là luật quán tính. Ông rất thích đặt ra từ mới, và cũng mê thơ: về sau ông viết hẳn một cuốn sách về luật làm thơ, có lúc còn ký tên là "tác giả" của cuốn ấy. Chữ "signature", tức là ký số, thì đến năm 1895 mới có, trong một bài báo của Georg Frobenius.

*Nguồn: J. J. O'Connor và E. F. Robertson, "James Joseph Sylvester", MacTutor. J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", MacTutor.*
