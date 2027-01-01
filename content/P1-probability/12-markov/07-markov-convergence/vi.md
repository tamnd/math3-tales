---
title: Hai con cọp giấy
form: 2
quote: "Sau ba tuần thì chẳng ai còn biết lúc đầu tôi giận chuyện gì. Tôi cũng quên rồi, mà tôi vẫn đang giận."
by: "Nhân viên hải quan, vào một ngày thứ Sáu"
---

Sáng thứ Ba, kính viễn vọng chẳng cho thấy gì. Bà Murloda vặn cái vòng ra rồi lại vặn vào, nhưng trong đó trắng xóa từ mép này sang mép kia, và đâu đó bên dưới cái cồng, nước nhỏ từng giọt. Bà ghi ngày tháng vào sổ rồi để trống phần còn lại của dòng.

"Sao bà không ghi 'khu vườn'?" Oliver hỏi. Ghi thế thì dễ trúng nhất mà.

"Bà chỉ ghi nó đã ở đâu," bà Murloda nói. "Hôm nay thì bà không biết."

Sáng thứ Tư, dòng ấy cũng để trống. Vậy dấu chân cuối cùng có người nhìn thấy là dấu chân hôm thứ Hai, trong khu vườn. Với thứ Ba thì nó còn có giá trị, vì sau một đêm ở khu vườn, con cọp lại ở đó với xác suất $\frac12$. Còn bây giờ? Một dấu chân như thế dùng được bao lâu? Oliver bảo đến một ngày nào đó nó phải thành vô dụng. Alice bảo không bao giờ, vì ngày nào cũng phụ thuộc vào ngày liền trước, cứ thế lùi mãi về thứ Hai. Theo bạn thì ai đúng?

::: {.verse}
**Sương**

| Sông đêm đứng dậy vào nhà,
| đèn trên phố tắt, cầu xa mất dần.
| Người đưa thư lấy tay lần
| theo tường mà bước, đếm chân qua cầu.
|
| Dấu chân cọp ở nơi đâu?
| Sương nằm lên đấy, một màu trắng tinh.
| Bà ngồi ghi sổ, lặng thinh:
| ngày thì có đấy, hành trình thì không.
:::

## Một dấu chân đáng giá bao nhiêu

Alice muốn đo xem sao, và cô muốn đo bằng những lần cược.

Oliver sẽ giả vờ như mình đã ngủ suốt ngày thứ Hai. Cậu biết quy tắc và năm trọng số ở truyện 12.6, nhưng không biết dấu chân. Alice thì biết dấu chân. Cược là thế này: ta kể tên vài nơi trong năm nơi, và ta thắng nếu con cọp ở một trong những nơi ấy. Nếu với mọi cách cược, xác suất của Alice và của Oliver gần như bằng nhau, thì dấu chân gần như chẳng đáng giá gì.

Với ngày thứ Ba, Alice có $\frac12$ cho khu vườn và $\frac18$ cho mỗi nơi khác. Oliver có $\frac25$ và bốn lần $\frac3{20}$. Khi cược vào khu vườn, xác suất của Alice lớn hơn một khoảng $\frac12-\frac25=\frac1{10}$. Khi cược vào khu vườn hoặc quán trà, xác suất ấy chỉ còn lớn hơn $\frac58-\frac{11}{20}=\frac3{40}$, vì ở quán trà thì Oliver có xác suất lớn hơn. Khi cược vào bốn nơi ngoài khu vườn thì Oliver hơn, và lại hơn $\frac1{10}$. Với mỗi nơi trong năm nơi, ta chọn hoặc không chọn, nên có $2\cdot2\cdot2\cdot2\cdot2=32$ cách cược. Trong đó có cả hai cách ngớ ngẩn: không chọn nơi nào và chọn cả năm nơi. Không cách nào cho chênh lệch lớn hơn $\frac1{10}$.

Chênh lệch lớn nhất ấy gọi là **khoảng cách** giữa hai hàng xác suất. Muốn tìm nó, ta cược vào tất cả những nơi mà Alice có xác suất lớn hơn. Mỗi nơi như thế làm cô hơn thêm một ít, còn mỗi nơi khác lại lấy bớt đi. Nếu cược vào tất cả những nơi mà Oliver hơn thì cũng ra đúng số ấy.

![Hình 1. Các xác suất cho ngày thứ Ba, khi biết và khi không biết dấu chân. Chỉ riêng khu vườn đã cho chênh lệch lớn nhất.](figs/01-vi.svg)

Với những buổi sáng sau, Alice chỉ cần một số. Gọi $x$ là xác suất của cô cho khu vườn. Bốn nơi kia chia đều phần còn lại, nên cược vào khu vườn vẫn là cách cho chênh lệch lớn nhất. Sau một đêm nữa, xác suất của cô là

$$\tfrac12x+\tfrac13(1-x)=\tfrac13+\tfrac16x.$$

Làm phép tính ấy với $\frac25$ của Oliver thì vẫn ra $\frac25$. Lấy hiệu của hai bên thì $\frac13$ mất đi, chỉ còn lại một phần sáu của chênh lệch cũ:

| Buổi sáng | số đêm từ khi có dấu chân | khu vườn, Alice | khu vườn, Oliver | khoảng cách |
|---|:---:|:---:|:---:|:---:|
| thứ Hai | 0 | 1,0000 | 0,4000 | 3/5 |
| thứ Ba | 1 | 0,5000 | 0,4000 | 1/10 |
| thứ Tư | 2 | 0,4167 | 0,4000 | 1/60 |
| thứ Năm | 3 | 0,4028 | 0,4000 | 1/360 |
| thứ Sáu | 4 | 0,4005 | 0,4000 | 1/2160 |

Thế là Alice đúng: khoảng cách không bao giờ bằng $0$. Nhưng Oliver cũng chẳng sai mấy. Sau chín đêm, nó nhỏ hơn một phần mười sáu triệu, và vì chừng ấy thì chẳng ai phải rửa thêm hay bớt một cái đĩa nào.

Nếu dấu chân ở quán trà thì lâu quên hơn, vì sáng hôm sau con cọp chắc chắn không ở quán trà, cũng không ở vườn quả. Các khoảng cách khi ấy là $\frac{17}{20}$, $\frac{11}{30}$, rồi khoảng $0{,}23$ và $0{,}15$. (Hai số sau do máy tính lần theo cái bảng, từng đêm một.)

![Hình 2. Khoảng cách tới năm trọng số, đêm này qua đêm khác, khi dấu chân ở khu vườn và khi dấu chân ở quán trà.](figs/02-vi.svg)

## Kẻ không hề quên

Alice chưa vừa lòng. Thừa số $\frac16$ là của riêng cái bảng này. Mà con cọp thiếc trên đồng hồ của tháp thì chẳng quên gì cả. Bốn cánh cửa của nó, mỗi cửa có trọng số $\frac14$. Nếu ta đã thấy nó ở quán trà, thì sau mỗi số chẵn buổi sáng nó ở quán trà hoặc ở vườn quả, với xác suất $1$. Theo các trọng số thì cách cược ấy chỉ có $\frac12$. Khoảng cách là $\frac12$ sau hai buổi sáng, và vẫn là $\frac12$ sau một trăm buổi sáng.

Một cuộc đi không nhất thiết phải quên nơi xuất phát. Tại sao con cọp thật lại quên? Alice muốn có một lý do nhìn thấy được, và dùng được cho cả những cái bảng khác.

## Hai con cọp bằng giấy

Thứ Năm, bà Murloda lấy cái túi giấy đựng đậu hôm nọ và cắt ra hai con cọp. Alice đặt con của mình ở khu vườn, nơi có dấu chân cuối cùng. Con cọp của Oliver thì không được biết gì về dấu chân. Vì vậy cậu viết hai mươi mảnh giấy, tám mảnh ghi "khu vườn", mỗi nơi khác ba mảnh, rồi rút một mảnh. Trên đó ghi "vườn quả". Như thế, con cọp của cậu xuất phát với năm trọng số. Mà qua một đêm thì các trọng số ấy không đổi, truyện 12.6 đã cho thấy điều đó. Nên với ai chưa xem mảnh giấy, đêm nào về sau con cọp của Oliver cũng vẫn có đúng năm trọng số ấy.

Rồi hai bạn cho hai con cọp đi theo quy tắc, mỗi con có đồng xu và xúc xắc riêng. Trên bàn, một đêm dài một phút.

| Số đêm | 0 | 1 | 2 | 3 | 4 |
|---|:---:|:---:|:---:|:---:|:---:|
| Cọp của Alice | khu vườn | gác diều | quán trà | bến phà | quán trà |
| Cọp của Oliver | vườn quả | khu vườn | vườn quả | gác diều | quán trà |

![Hình 3. Đường đi của hai con cọp giấy. Sau đêm thứ tư, cả hai đều ở quán trà.](figs/03-vi.svg)

Oliver đã với tay lấy đồng xu thì Alice giữ tay áo cậu lại.

"Giả sử bây giờ có người bước vào, người ấy có biết con nào xuất phát từ khu vườn không?" cô hỏi.

Không thể biết được. Quy tắc chỉ nhìn chỗ con cọp đang đứng, mà cả hai đang đứng cùng một chỗ. Với mọi điều sắp tới, hai con có những xác suất như nhau. Một đồng xu và một con xúc xắc là đủ cho cả hai, và Oliver lấy sợi chỉ buộc hai chân trước của chúng lại với nhau. Từ nay chúng đi tay trong tay, à không, chân trong chân.

Con cọp của Alice vẫn là một con cọp đúng nghĩa. Nếu chỉ nhìn riêng nó, thì bước nào nó cũng đi theo quy tắc, lúc đầu bằng đồng xu của mình, về sau bằng đồng xu chung. Con của Oliver cũng vậy.

![Hình 4. Từ đây trở đi, một bước là bước của cả hai.](figs/04-vi.svg)

Bây giờ hãy nghĩ đến một cách cược bất kỳ cho một buổi sáng về sau. Nếu đến lúc ấy hai con đã gặp nhau thì chúng ở cùng một nơi, và chúng cùng thắng hoặc cùng thua. Chỉ khi chưa gặp nhau thì mới có thể có một con thắng một mình. Vậy với mọi cách cược, xác suất của hai con chênh nhau nhiều nhất là bằng xác suất chúng chưa gặp nhau:

$$\text{khoảng cách}\ \le\ \text{xác suất hai con chưa gặp nhau}$$

Vì đêm nào con cọp của Oliver cũng có năm trọng số, nên đây chính là khoảng cách trong cái bảng ở trên: dấu chân còn đáng giá bao nhiêu.

## Thế nào cũng có lúc gặp

Hai con cọp đang đứng khác chỗ, xác suất để sau đêm tới chúng ở cùng một nơi là bao nhiêu? Có ba trường hợp.

| Chúng đang đứng | Chúng có thể gặp nhau | Xác suất |
|---|---|:---:|
| một con ở khu vườn, con kia ở nơi khác | ở khu vườn, hoặc ở hai nơi kề bên nơi khác ấy | $\frac12\cdot\frac13+2\cdot\frac18\cdot\frac13=\frac14$ |
| đối diện nhau trên vòng | ở khu vườn hoặc ở hai nơi nằm giữa chúng | $3\cdot\frac13\cdot\frac13=\frac13$ |
| cạnh nhau trên vòng | chỉ ở khu vườn | $\frac13\cdot\frac13=\frac19$ |

Vậy dù đứng ở đâu, chúng cũng gặp nhau với xác suất ít nhất $\frac19$. Do đó xác suất để sau $n$ đêm chúng vẫn chưa gặp nhau nhiều nhất là $\left(\frac89\right)^n$, và với 30 đêm thì số này đã nhỏ hơn $0{,}03$. Chỉ cần có thế. Chẳng còn dấu vết gì của nơi xuất phát.

Cận này khá thô. Thật ra hai con tìm thấy nhau sớm hơn. Mảnh giấy của Oliver ghi "khu vườn" với xác suất $\frac25$. Nếu không, thì sau đêm đầu hai con vẫn ở khác chỗ với xác suất $\frac34$. Ta được $\frac35\cdot\frac34=0{,}45$. Với những đêm sau thì cần một danh sách mọi cặp nơi, và việc ấy chúng tôi để cho máy tính: khoảng $0{,}35$ sau hai đêm và $0{,}27$ sau ba đêm. Còn khoảng cách thì nhỏ hơn nhiều.

![Hình 5. Xác suất hai con cọp giấy chưa gặp nhau, và khoảng cách giữa hai hàng xác suất. Thanh khoảng cách không bao giờ cao hơn thanh kia.](figs/05-vi.svg)

Trong lý do này không có thừa số $\frac16$, nên nó dùng được cho cả những cái bảng khác. Hãy lấy bất kỳ cuộc đi nào có hữu hạn nơi, từ nơi nào cũng tới được mọi nơi khác, và không có nhịp. Theo truyện 12.3, có một số $N$ sao cho sau $N$ đêm, từ nơi nào cũng có thể đang ở bất kỳ nơi nào. Thế thì hai con cọp dù đứng ở đâu cũng gặp nhau trong vòng $N$ đêm với một xác suất khác $0$, và cơ hội ấy cứ đến hết lần này đến lần khác.

Còn hai con cọp thiếc thì sao? Nếu một con xuất phát từ quán trà, con kia từ gác diều, thì sáng nào cả hai cũng cùng đổi phía, và chúng không bao giờ gặp nhau.

![Hình 6. Hai con cọp thiếc. Khi một con ở cửa xanh thì con kia ở cửa cam.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ một dòng để trống trong sổ đến năm trọng số.](figs/07-vi.svg)

"Vậy là cuối cùng nó nằm xuống trên năm trọng số, như nằm trên năm cái gối," Oliver nói.

Nhưng hai con cọp giấy có nằm xuống đâu. Chân buộc vào nhau, chúng đi tiếp đến gác diều, đến khu vườn, thêm một đêm nữa ở khu vườn, rồi đến bến phà. Cái đứng yên lại là hàng xác suất. Con cọp thì vẫn đi, và đâu đó ngoài màn trắng kia, con cọp thật cũng đang đi như thế.

::: {.verse}
**Hai con cọp giấy**

| Một con đứng giữa vườn hoa,
| con kia dưới gốc lê già đứng trông.
| Mỗi con một chiếc xu đồng,
| đường ai nấy bước, chẳng mong gặp người.
|
| Quán trà đêm ấy cùng ngồi,
| sợi dây buộc lại một đôi chân mềm.
| Từ đây chung bước ngày đêm,
| lê, hoa, lối cũ ai tìm cho ra?
:::

Suốt chín buổi sáng, dòng trong sổ để trống. Trên bàn, hai con cọp giấy đã ngủ từ lâu ở bến phà, chân vẫn buộc vào nhau.

"Dấu chân thứ Hai dùng hết rồi," Alice nói. "Mình chỉ còn lại năm con số."

"Mà chắc giờ này nó đói rồi đấy," bà Murloda nói.

Có thể làm được gì cho một con cọp không ai nhìn thấy, khi trong tay chỉ có năm trọng số?

## Bí mật toán học

> Cho $\mu$ và $\nu$ là hai phân phối trên cùng một tập trạng thái. **Khoảng cách** của chúng (tên đầy đủ: khoảng cách biến phân toàn phần) là chênh lệch lớn nhất trong mọi cách cược $B$:
>
> $$d(\mu,\nu)=\max_B|\mu(B)-\nu(B)|=\frac12\sum_j|\mu(j)-\nu(j)|.$$
>
> **Hai cuộc đi cùng nhau (ghép cặp, coupling).** Cho hai cuộc đi xuất phát với $\mu$ và với $\nu$, theo cùng một bảng $P$, và đi chung với nhau kể từ khi gặp nhau. Khi đó
>
> $$d(\mu P^n,\nu P^n)\le\mathbb P(\text{sau }n\text{ bước chúng chưa gặp nhau}).$$
>
> **Định lý hội tụ.** Nếu một xích có hữu hạn trạng thái, bất khả quy và có chu kỳ $1$, và $\pi$ là phân phối dừng của nó, thì có các số $C$ và $\alpha<1$ sao cho với mọi cách xuất phát $\mu$ và mọi $n\ge0$
>
> $$d(\mu P^n,\pi)\le C\,\alpha^n.$$

Cách đọc các ký hiệu: hai chữ Hy Lạp $\mu$ và $\nu$ (đọc là "muy" và "nuy") là hai hàng xác suất, còn $\mu(B)$ là tổng các xác suất của những nơi thuộc $B$. $\mu P^n$ là hàng ấy sau $n$ bước, như ở truyện 12.2. Chữ $\alpha$ đọc là "an-pha". $P$ là cái bảng, còn $\mathbb P$ là ký hiệu của xác suất, như ở truyện 12.1. Vì sao có số $\frac12$? Tổng của mỗi hàng đều bằng $1$. Vì thế phần $\mu$ hơn $\nu$ ở một số nơi đúng bằng phần $\nu$ hơn $\mu$ ở những nơi còn lại. Tổng ở vế phải cộng cả hai phần, mà khoảng cách chỉ là một phần.

Với con cọp, có thể lấy $C=1$ và $\alpha=\frac89$. Cuốn giáo trình làm bước cuối cùng cho mọi xích thuộc loại này. Định lý nói về các xác suất. Nó không nói rằng chính cuộc đi sẽ dừng lại.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Khoảng cách giữa hai hàng xác suất | Cách cược mà Alice hơn Oliver nhiều nhất | Nói được một tin đáng giá bao nhiêu |
| Ghép cặp | Hai con cọp giấy có sợi chỉ buộc chân | So sánh hai hàng mà không cần biết chúng |
| Mất dấu nơi xuất phát | Mỗi đêm gặp nhau với xác suất ít nhất $\frac19$ | Dùng năm trọng số khi tin đã cũ |
| Không quên | Hai con cọp thiếc không bao giờ gặp nhau | Nhắc ta xem có nhịp hay không trước đã |
| Một cận thô | $\left(\frac89\right)^n$ cho việc chưa gặp nhau | Nói được sau bao nhiêu đêm thì chắc chắn là đủ |

## Thử nghĩ xem

1. Có dấu chân ở quán trà. Với sáng hôm sau, Alice có $\frac13$ cho mỗi nơi trong ba nơi: khu vườn, gác diều và bến phà. Đánh cuộc thế nào thì cô khác với năm trọng số nhiều nhất, và khác bao nhiêu?
2. Ngọn đèn ở truyện 12.6: nếu tối nay sáng thì tối mai nó tắt với xác suất $\frac14$. Nếu tối nay tắt thì tối mai nó sáng với xác suất $\frac12$. Trọng số của "sáng" là $\frac23$. Tối nay đèn sáng. Mỗi tối khoảng cách tới các trọng số được chia cho mấy? Sau bao nhiêu tối thì nó nhỏ hơn $\frac1{1000}$?
3. Hai con bướm đêm bay trên một vòng sáu ngọn đèn, mỗi con theo đồng xu riêng mà sang trái hoặc sang phải. Chúng xuất phát từ hai ngọn đèn kề nhau. Chúng có thể gặp nhau ở một ngọn đèn không? Điều gì thay đổi nếu mỗi tối, mỗi con tung đồng xu trước để xem có ở lại không?

::: {.answers}
**Lời giải.** 1. Cô hơn ở gác diều và ở bến phà, mỗi nơi hơn $\frac13-\frac3{20}=\frac{11}{60}$. Đánh cuộc vào hai nơi ấy cho $\frac{11}{30}$. Ở khu vườn thì cô có ít hơn $\frac25$. 2. Nếu $x$ là xác suất của "sáng" thì số tiếp theo là $\frac34x+\frac12(1-x)=\frac12+\frac14x$. Vậy khoảng cách được chia cho $4$. Lúc đầu nó là $\frac13$, và sau $n$ tối nó là $\frac13\cdot\frac1{4^n}$. Với $n=4$ thì được $\frac1{768}$, với $n=5$ thì được $\frac1{3072}$. Vậy cần năm tối. 3. Không. Hãy đánh số các ngọn đèn từ 1 đến 6. Một con ở ngọn đèn số chẵn, con kia ở ngọn đèn số lẻ, và mỗi tối cả hai đều đổi từ chẵn sang lẻ hoặc ngược lại. Nếu mỗi con còn được phép ở lại, thì một con có thể ở lại trong khi con kia bay tới, nên ngay tối đầu tiên chúng đã có thể gặp nhau. Khi ấy không còn nhịp nữa, và theo định lý thì chẳng còn dấu vết gì của nơi xuất phát.
:::

## Ghi chú lịch sử

**Tập hồ sơ đợi sáu mươi năm.** Wolfgang Doeblin sinh ở Berlin năm 1915. Cha ông là Alfred Döblin, người viết cuốn tiểu thuyết "Berlin Alexanderplatz". Gia đình chạy sang Paris, và ở đó ông nhận bằng tiến sĩ năm 1938. Cũng trong năm ấy, ông cho hai xích cùng đi cho đến khi chúng gặp nhau. Trước những năm 1970, ít người để ý đến điều này. Ngày nay nó là công cụ mà ai làm trong ngành cũng dùng. Khi đi lính, ông vẫn làm toán, và tháng 2 năm 1940 ông gửi đến Viện Hàn lâm Khoa học ở Paris một tập hồ sơ niêm phong. Ông mất vào tháng 6 năm đó. Tập hồ sơ được mở vào tháng 5 năm 2000.

*Nguồn: MacTutor, "Wolfgang Doeblin". W. Doeblin, Mathématique de l'Union Interbalkanique 2 (1938), 77-105.*

**Bảy lần xáo bài.** Xáo bài cũng là một cuộc đi. Các nơi của nó là mọi thứ tự của 52 lá bài, và cuối cùng thì thứ tự nào cũng có trọng số như nhau. Năm 1992, Dave Bayer và Persi Diaconis tính ra khoảng cách cho kiểu xáo thông thường, trong đó hai nửa bộ bài đan vào nhau. Sau bảy lần xáo, khoảng cách ấy vào khoảng $0{,}33$, và từ đó trở đi mỗi lần xáo thêm lại làm nó nhỏ đi chừng một nửa. Tờ New York Times đã viết về chuyện này từ ngày 9 tháng 1 năm 1990. Số $0{,}33$ đã đủ nhỏ hay chưa thì còn tùy ta chơi ăn thua cái gì.

*Nguồn: D. A. Levin, Y. Peres, E. Wilmer, "Markov Chains and Mixing Times", chương 8. D. Bayer, P. Diaconis, Annals of Applied Probability 2 (1992), 294-313.*
