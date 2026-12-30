---
title: Những thứ biến mất khi qua cổng
form: 2
quote: "Nhặt được: một chấm đen. Người đến nhận khai đó là cái ô, sáng nay còn cao lắm."
by: "Sổ của rơi ở tiệm ông Edmund"
---

Oliver muốn đòi lại ô của mình. Cậu đã dựng cái ô đứng thẳng trước cánh cổng chuyên ép bẹp đồ vật rồi đẩy qua, và phía bên kia chỉ thấy một dấu chấm đen trên nền đá trắng.

Ông Edmund bảo ba mươi năm nay ở cửa hàng này không mất thứ gì. Oliver đáp rằng có chứ, chính mắt cậu thấy ở đây vừa mất một Cái Không. Ông Edmund bèn đề nghị bán lại dấu chấm cho cậu, giảm nửa giá.

Oliver mượn luôn cái ô của ông Edmund, đặt nằm xuống sàn trước cổng rồi đẩy lần nữa. Lần này cái ô ra nguyên vẹn, dài đúng như cũ, còn cả cái cán cong. Vẫn cánh cổng ấy. Vậy cổng nuốt những gì, và cho những gì đi qua?

## Cánh cổng chỉ hỏi hai câu

Gian sảnh có cả bề cao chứ không phẳng như tờ giấy, nên một mũi tên trong đó cần ba số: mấy bước sang phải, mấy bước lên trước, mấy bước lên cao. Cổng ép bẹp, trong truyện này gọi là $T$, giống một người ghi sổ chỉ hỏi và chép hai số đầu. Cột dành cho số thứ ba bỏ trắng.

$$T(x,y,z)=(x,y)$$

Mũi tên nào cũng bắt đầu từ chiếc đinh. Cái ô dài hai bước nằm trên sàn, một đầu đặt vào đinh, là mũi tên $(2,0,0)$. Qua cổng được $(2,0)$, chẳng thiếu thứ gì. Cái ô dựng đứng trên đinh là mũi tên $(0,0,2)$. Cái ô ấy chỉ có chiều cao, mà chiều cao thì cổng không hỏi. Thế là ra $(0,0)$.

![Hình 1. Hai cái ô dài bằng nhau. Nằm thì qua được cả cái, đứng thì chỉ còn một dấu chấm.](figs/01-vi.svg)

Cô bé Alice kê ra những thứ đi ra thành vector $\mathbf 0$: cây nến đặt trên đinh, cột cờ dựng trên đinh, sợi dây buộc vào đinh thả xuống giếng, và cái ô dài ngắn thế nào cũng được, miễn là đứng thật thẳng ở đó. Danh sách ấy là cả đường thẳng đứng đi qua chiếc đinh, gồm mọi mũi tên $(0,0,z)$. Đó là **hạt nhân** của cánh cổng, viết là $\ker T$. Hạt nhân gồm tất cả những gì đi vào mà đi ra thành $\mathbf 0$.

Rồi cô sang phía bên kia và hỏi những gì có thể đi ra. Ở đây là cả mặt sàn, vì vật nằm ở $(x,y)$ thì đi ra ngay ở $(x,y)$. Tất cả những gì đi ra được gọi là **ảnh**, viết là $\operatorname{im}T$.

Oliver cứ tưởng hạt nhân là một cái kho sau cổng, nên chạy ra đó tìm ô. Nhưng hạt nhân nằm ở phía đi vào, gồm những cái ô còn nguyên chưa ai đẩy. Phía bên kia cổng chỉ có ảnh thôi.

| | Hạt nhân | Ảnh |
|---|---|---|
| Ở phía nào? | Trước cổng | Sau cổng |
| Gồm những gì? | Mọi mũi tên đi ra thành $\mathbf 0$ | Mọi mũi tên có thể đi ra |
| Với cổng này | Đường thẳng đứng, $(0,0,z)$ | Cả mặt sàn, $(x,y)$ |

![Hình 2. Hạt nhân là một đường thẳng trong căn phòng trước cổng. Ảnh là mặt sàn phía sau cổng.](figs/02-vi.svg)

Không phải gom bừa thế nào cũng được hai thứ này. Nếu hai mũi tên cùng ra $\mathbf 0$ thì tổng của chúng ra $\mathbf 0+\mathbf 0=\mathbf 0$. Kéo giãn một mũi tên trong đó thì kết quả cũng chỉ là $\mathbf 0$ kéo giãn ra, vẫn là $\mathbf 0$. Vậy cứ cộng và kéo giãn trong hạt nhân thì không bao giờ ra khỏi hạt nhân. Nói cách khác, hạt nhân là một không gian con: một đường thẳng, một mặt phẳng hay một không gian lớn hơn đi qua chiếc đinh, hoặc chỉ riêng chiếc đinh. Ảnh cũng là không gian con. Hai vật đã đi ra được thì tổng của chúng cũng đi ra được, chỉ cần đẩy tổng hai vật ban đầu. Cả hai lý do đều dựa vào hai điều ở truyện 6.1, nên cổng nào không giữ hai điều ấy thì không chắc được như vậy.

## Con mèo trên nóc tủ

Cách đinh ba bước sang phải và một bước lên trước có một cái tủ cao. Euclid, con mèo đen của cửa hàng, đang ngủ trên nóc tủ, cách sàn năm bước. Ngay phía dưới, trên sàn, một con chuột đang gặm vụn bánh, và nó có đủ lý do để gặm thật khẽ. Ở ngăn giữa có một cái đèn. Cả ba đều không ở chỗ chiếc đinh. Với một vật ở nơi khác, ta lấy mũi tên đi từ đinh đến chỗ của nó. Vậy con mèo ở $(3,1,5)$, con chuột ở $(3,1,0)$. Oliver đẩy cả cái tủ qua cổng. Mèo, đèn và chuột ra cùng một chỗ, là $(3,1)$.

![Hình 3. Mèo, đèn và chuột ở ba độ cao khác nhau. Sau cổng, cả ba cùng nằm ở (3, 1).](figs/03-vi.svg)

::: {.verse}
**Mèo và chuột**

| Mèo ngủ trên nóc tủ,
| Chuột gặm bánh dưới sàn.
| Cổng kêu lên một tiếng,
| Cả hai ra an toàn.
|
| Đi ra cùng một chỗ,
| Mèo nhìn chuột ngẩn ngơ.
| Lúc nãy ai cao thấp,
| Cổng có hỏi bao giờ.
|
| Sang phải: cổng có ghi.
| Lên trước: cổng có ghi.
| Còn cao bao nhiêu nhỉ?
| Cột ấy chẳng có gì.
:::

Chỗ con mèo khác chỗ con chuột ở điểm nào? Lấy $(3,1,5)$ trừ $(3,1,0)$ thì được $(0,0,5)$, một mũi tên thẳng đứng, thuộc hạt nhân. Những vật đi ra giống nhau thì bao giờ cũng thế. Nếu $T(\mathbf u)=T(\mathbf v)$ thì $T(\mathbf u-\mathbf v)=T(\mathbf u)-T(\mathbf v)=\mathbf 0$, tức là phần chênh giữa hai vật biến mất ở cổng. Ngược lại, phần chênh biến mất thì hai vật đi ra giống nhau.

Vậy hạt nhân cho biết cổng mù trước cái gì. Muốn tìm mọi vật tới chỗ $(3,1)$, ta lấy một vật đã tới đó, chẳng hạn con chuột, rồi cộng thêm từng mũi tên của hạt nhân. Kết quả là cả đường thẳng đứng đi qua con chuột.

## Ông Edmund cân hai quả táo

Ông Edmund có một cái cân một đĩa. Ông đặt hai quả táo lên, kim chỉ $300$ gam. Ông cân lại lần nữa, kim vẫn chỉ $300$ gam. Bây giờ ông muốn biết mỗi quả nặng bao nhiêu.

Cái cân cũng là một cánh cổng, ta gọi là $S$. Hai số đi vào, một số đi ra, $S(x,y)=x+y$, và hai điều đều được giữ. Oliver bảo hai quả $300$ gam thì mỗi quả $150$, và đã cầm bút định ghi. Nhưng chiếc kim đâu có nói thế:

| Quả thứ nhất | Quả thứ hai | Kim chỉ | Chênh so với $(150,150)$ |
|---:|---:|---:|---|
| $150$ | $150$ | $300$ | $(0,0)$ |
| $100$ | $200$ | $300$ | $(-50,50)$ |
| $180$ | $120$ | $300$ | $(30,-30)$ |
| $250$ | $50$ | $300$ | $(100,-100)$ |

Hãy nhìn cột cuối. Quả này thêm bao nhiêu thì quả kia bớt bấy nhiêu. Những phần chênh ấy là các mũi tên $(t,-t)$, và chúng làm thành hạt nhân của cái cân, vì $t-t=0$. (Không quả táo nào nặng âm ba mươi gam, nhưng phần chênh thì có thể âm.) Vậy mọi nghiệm của $x+y=300$ là một nghiệm cộng với hạt nhân:

$$(150,150)+t\,(1,-1)$$

![Hình 4. Những cặp cân ra cùng một số nằm trên cùng một con phố. Các con phố song song với nhau, và hạt nhân là con phố mang số 0.](figs/04-vi.svg)

Trong hình, mỗi số trên cân có một con phố riêng. Cái cân phân biệt được phố này với phố kia, nhưng không phân biệt được hai nhà cùng phố. Cân thêm lần thứ ba cũng vô ích. Phải hỏi thêm một câu khác. Nếu ông Edmund nhấc quả thứ nhất ra và kim tụt xuống $120$ thì ông biết quả thứ hai, thế là biết cả hai quả. Hai số đọc được, $(x+y,\ y)$, hợp thành một cánh cổng có hạt nhân chỉ gồm $(0,0)$, vì nếu $y=0$ và $x+y=0$ thì $x=0$.

## Không lẫn vật nào, không sót chỗ nào

Cổng gọi là **đơn ánh** nếu hai vật khác nhau luôn đi ra khác nhau. Với một ánh xạ bất kỳ, muốn biết điều đó phải so từng cặp một. Với ánh xạ tuyến tính thì chỉ cần nhìn một chỗ: ánh xạ là đơn ánh khi và chỉ khi hạt nhân bằng $\{\mathbf 0\}$. Lý do có hai nửa. Nửa thứ nhất: giả sử hạt nhân bằng $\{\mathbf 0\}$. Hai vật đi ra giống nhau thì chênh nhau một mũi tên của hạt nhân, như mèo chênh chuột mũi tên $(0,0,5)$. Nhưng bây giờ trong hạt nhân chỉ có $\mathbf 0$, nên hai vật ấy vốn là một. Nửa thứ hai: giả sử hạt nhân còn một mũi tên khác, chẳng hạn cái ô dựng đứng. Cái ô đi ra thành $\mathbf 0$, mà chiếc đinh cũng đi ra thành $\mathbf 0$. Vậy có hai vật khác nhau đi ra giống nhau, và cổng không đơn ánh.

Hạt nhân không bao giờ rỗng. Chiếc đinh đi vào thì bao giờ cũng đi ra là chiếc đinh. Hạt nhân chỉ có mỗi $\mathbf 0$ là hạt nhân nhỏ nhất.

Cổng gọi là **toàn ánh** nếu mọi vật trong không gian đích đều có thể đi ra, nghĩa là ảnh bằng cả không gian đích. Đơn ánh là chuyện trước cổng, toàn ánh là chuyện sau cổng, nên có thể được cái này mà không được cái kia:

| Cổng | Hạt nhân | Đơn ánh? | Ảnh | Toàn ánh? |
|---|---|---|---|---|
| Ép bẹp, $(x,y,z)\mapsto(x,y)$ | Đường thẳng đứng | Không | Cả mặt sàn | Có |
| Cái cân, $(x,y)\mapsto x+y$ | Đường thẳng của $(1,-1)$ | Không | Mọi số | Có |
| Trải bức vẽ xuống sàn, $(x,y)\mapsto(x,y,0)$ | Chỉ có $\mathbf 0$ | Có | Mặt sàn, không phải cả phòng | Không |
| Kéo giãn, $(x,y)\mapsto(2x,y)$ | Chỉ có $\mathbf 0$ | Có | Cả mặt phẳng | Có |

Chỉ với cổng cuối cùng, mũi tên nào ở phía bên kia cũng lần ngược về được. Không đơn ánh thì không biết vật gì đã đi vào. Không toàn ánh thì phía bên kia có những chỗ chẳng vật nào đi ra tới, và từ những chỗ ấy không có gì để trả lại.

## Độ dốc quên mất điều gì

Ở trường bạn đã gặp một hạt nhân rồi. Cánh cổng nhận một đường cong và trả lại độ dốc tại từng chỗ là cổng tuyến tính. Hai đường $y=x^2$ và $y=x^2+3$ ở đâu cũng dốc như nhau, đều là $2x$. Đó là cùng một cái lòng chảo, một lần đặt trên mặt đất, một lần kê lên chiếc bàn cao ba bước. Ai chỉ nghe kể về độ dốc thì không biết lòng chảo được kê cao bao nhiêu.

![Hình 5. Cùng một đường cong vẽ hai lần. Tại mỗi chỗ hai đường dốc như nhau, và luôn cách nhau đúng 3.](figs/05-vi.svg)

Hai đường cong có độ dốc như nhau ở mọi chỗ thì hiệu của chúng chỗ nào cũng có độ dốc $0$, tức là một đường nằm ngang, một hằng số. Các hằng số ấy chính là hạt nhân. Vì vậy khi đi ngược từ đạo hàm về hàm số, ta phải viết $+C$: một nghiệm cộng với hạt nhân, hệt như với hai quả táo.

Phim X-quang cũng do một cánh cổng kiểu này làm ra. Một chấm xám trên phim cho biết tia sáng đã gặp bao nhiêu thứ trên cả quãng đường xuyên qua cơ thể, chứ không cho biết gặp ở sâu hay nông. Bác sĩ mắc đúng cái khó của ông Edmund, và cũng gỡ bằng đúng cách ấy: hỏi lại từ một phía khác.

## Con đường đã đi

![Hình 6. Tóm tắt cả truyện. Những vật chênh nhau một mũi tên của hạt nhân, như mèo và chuột, thì đi ra cùng một chỗ, và tất cả những chỗ ấy làm thành ảnh.](figs/06-vi.svg)

Còn cái ô thì sao? Chỉ có dấu chấm thì không ai dựng lại được cái ô. Cây nến cũng để lại một dấu chấm như thế, cột cờ cũng vậy. Cánh cổng hỏi hai câu, mà cái ô dựng đứng chỉ trả lời được câu thứ ba. Rốt cuộc Oliver cũng mua dấu chấm với nửa giá, còn Alice viết lên tờ biên nhận:

::: {.verse}
**Hai câu hỏi**

| Câu đầu: cổng nuốt những ai?
| Hạt nhân đứng cả phía ngoài, chưa qua.
| Câu sau: cổng trả gì ra?
| Bao nhiêu chỗ tới, gộp là ảnh thôi.
| Mèo cùng chuột tới một nơi,
| Lấy mèo trừ chuột, hiệu ngồi hạt nhân.
:::

Nãy giờ ông Edmund vẫn bấm đốt ngón tay. Qua cổng này, ba chiều đi vào, hai chiều đi ra, một chiều biến mất. Cộng lại vẫn là ba, ông ưng lắm. Qua cái cân, hai chiều đi vào, một đi ra, một biến mất. Ông đi lấy một quyển sổ cái thật dày. Có phải cổng nào tính sổ cũng khớp như thế?

## Bí mật toán học

> **Hạt nhân và ảnh.** Với ánh xạ tuyến tính $T:V\to W$,
>
> $$\ker T=\{\mathbf v\in V: T(\mathbf v)=\mathbf 0\},\qquad \operatorname{im}T=\{T(\mathbf v):\mathbf v\in V\}.$$
>
> Hạt nhân là không gian con của $V$, ảnh là không gian con của $W$.
>
> **Đơn ánh.** $T$ là đơn ánh khi và chỉ khi $\ker T=\{\mathbf 0\}$. **Toàn ánh.** $T$ là toàn ánh khi và chỉ khi $\operatorname{im}T=W$.
>
> **Mọi nghiệm.** Nếu $T(\mathbf x_0)=\mathbf b$ thì các nghiệm của $T(\mathbf x)=\mathbf b$ là đúng những vector $\mathbf x_0+\mathbf k$ với $\mathbf k\in\ker T$. Nếu $\mathbf b$ không thuộc ảnh thì phương trình vô nghiệm.

Dấu $\in$ đọc là "thuộc". Cặp ngoặc nhọn chứa một tập hợp, dấu hai chấm trong đó đọc là "sao cho" hoặc "với". Tập thứ nhất gồm mọi $\mathbf v$ thuộc $V$ sao cho $T(\mathbf v)$ bằng $\mathbf 0$. Tập thứ hai gồm mọi kết quả $T(\mathbf v)$ với $\mathbf v$ thuộc $V$. Nhiều sách tiếng Việt gọi hạt nhân là "nhân" hoặc "hạch" của ánh xạ.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Hạt nhân | Mọi thứ đứng thật thẳng | Biết cổng mù trước cái gì |
| Ảnh | Mặt sàn, nơi mọi vật đi ra tới | Biết kết quả nào có thể có |
| Cùng kết quả | Mèo và chuột, con trên con dưới | Phần chênh thuộc hạt nhân |
| Mọi nghiệm | Một con phố song song với hạt nhân | Có một nghiệm là có tất cả |
| Đơn ánh | Chỉ chiếc đinh đi ra ở chiếc đinh | Biết được vật gì đã đi vào |
| Toàn ánh | Phía bên kia không chỗ nào trống | Biết phương trình nào cũng có nghiệm |

## Thử nghĩ xem

1. Có người bảo bạn rằng sau một cánh cổng tuyến tính, chỉ duy nhất mũi tên $(1,2)$ tới được chỗ $(5,5)$. Những chỗ khác nhận mấy mũi tên?
2. Cổng $N(x,y)=(y,0)$ là tuyến tính. Hạt nhân của cổng là gì, ảnh là gì? Đẩy một mũi tên qua cổng hai lần thì sao?
3. Vì sao không có cổng tuyến tính nào có hạt nhân là đường thẳng $y=1$?

::: {.answers}
**Lời giải.** 1. Những vật tới cùng một chỗ là một vật trong số đó cộng với cả hạt nhân. Nếu chỉ có một vật thì hạt nhân là $\{\mathbf 0\}$. Vậy cổng là đơn ánh, và không chỗ nào nhận quá một mũi tên. Cũng có thể có chỗ chẳng nhận mũi tên nào. 2. Hạt nhân gồm mọi $(x,0)$, ảnh gồm mọi $(y,0)$, tức là cùng một đường thẳng, một lần ở trước cổng, một lần ở sau cổng. Lần đẩy đầu đưa mọi mũi tên về đường thẳng này, lần thứ hai đưa cả đường thẳng về $\mathbf 0$. 3. Đường $y=1$ không đi qua $(0,0)$, mà cổng tuyến tính nào cũng đưa vector $\mathbf 0$ về vector $\mathbf 0$. Đường này cũng không phải không gian con: $(0,1)+(0,1)=(0,2)$ không nằm trên đó.
:::

## Ghi chú lịch sử

**Hỏi từ nhiều phía.** Thông cáo của Giải Nobel Y học năm 1979 viết rằng trên phim X-quang "chiều sâu bị mất", và mọi chi tiết nằm trên đường đi của tia đều chồng lên nhau. Giải năm ấy trao cho Allan Cormack và Godfrey Hounsfield vì phép chụp cắt lớp có máy tính hỗ trợ. Theo cách làm của họ, tia quét qua một lát cắt mỏng của cơ thể theo nhiều hướng, rồi máy tính dựng lại lát cắt bằng cách giải rất nhiều phương trình với bấy nhiêu ẩn số. Chỉ chụp một hướng thì hạt nhân rất lớn. Càng hỏi nhiều hướng thì hạt nhân chung của tất cả càng nhỏ.

*Nguồn: "Giải Nobel Sinh lý học hoặc Y học năm 1979", thông cáo báo chí ngày 11 tháng 10 năm 1979, NobelPrize.org.*

**Hai hạt nhân trong một thứ tiếng.** Trong tiếng Anh, chữ *kernel* vốn chỉ phần nhân bên trong hạt. Năm 1903, Ivar Fredholm dùng chữ tiếng Pháp cùng nghĩa, *noyau*, để gọi một thứ khác: hàm số đứng dưới dấu tích phân trong một loại phương trình. Một năm sau, David Hilbert viết *Kern* bằng tiếng Đức. Hạt nhân trong truyện này có vẻ không dính dáng đến hạt nhân của hai ông. Lev Pontrjagin dùng chữ ấy trong đại số năm 1931, và bản tiếng Anh sau này của sách ông viết rằng đó là tập hợp mọi phần tử "đi vào phần tử đơn vị". Phần tử đơn vị là phần tử không làm thay đổi gì. Khi cộng các mũi tên thì đó là $\mathbf 0$.

*Nguồn: Jeff Miller và các cộng tác viên, "Những lần dùng sớm nhất của một số từ toán học (K)", kho tư liệu lịch sử toán học MacTutor.*
