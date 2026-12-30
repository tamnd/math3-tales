---
title: Cỗ máy không lọt cửa
form: 2
---

Lũ chim sẻ là những kẻ đầu tiên nhận ra cỗ máy mới không chịu vào nhà. Máy đứng trước cửa nhà kho gạch đỏ như con bò giữa đường đổi ý. Ông Edmund đo cái cửa hai lần, cả hai lần cửa vẫn rộng chừng ấy. Rồi ông đo cỗ máy. Máy có mười sáu ô cửa sổ, bốn hàng, mỗi hàng bốn ô.

Ông đặt làm máy này cho hai trong số các cửa hàng của mình. Một cửa hàng ở Làng Trên, trên núi, nơi người ta nuôi ong và nuôi dê. Cửa hàng kia ở Làng Dưới, bên bờ sông. Biết mỗi làng đặt bao nhiêu gói, máy tính ra phải lấy những gì trong kho.

| | Làng Trên, gói nhỏ | Làng Trên, gói lớn | Làng Dưới, gói nhỏ | Làng Dưới, gói lớn |
|---|---:|---:|---:|---:|
| Mật ong | 2 | 1 | 1 | 0 |
| Phô mai | 1 | 1 | 2 | 1 |
| Trà | 0 | 0 | 1 | 1 |
| Đường | 0 | 0 | 1 | 2 |

"Hay là cưa ra," Oliver nói. Mọi người nhìn cậu, rồi nhìn cái cưa của ông Edmund. Có thể cắt một ma trận thành nhiều mảnh, dùng từng mảnh một, mà vẫn được kết quả như khi còn nguyên không?

## Nhát cưa đầu tiên

Ông Edmund cưa một đường dọc, giữa hai làng, và một đường ngang, giữa phô mai và trà. Bốn mảnh nằm trên cỏ. Mảnh nào cũng là một cỗ máy bốn ô cửa sổ, mà cỡ ấy thì cửa nào cũng lọt.

$$M=\begin{pmatrix}A&B\\0&D\end{pmatrix}\qquad A=\begin{pmatrix}2&1\\1&1\end{pmatrix}\quad B=\begin{pmatrix}1&0\\2&1\end{pmatrix}\quad D=\begin{pmatrix}1&1\\1&2\end{pmatrix}$$

Mỗi mảnh gọi là một **khối**, và ma trận viết theo cách này gọi là **ma trận khối**. Số 0 to đứng thay cho cả một khối toàn số 0. Không con số nào thay đổi, cũng không con số nào dời chỗ. Ta chỉ lùi ra xa mà nhìn, xa đến mức bốn con số trông như một.

![Hình 1. Hai nhát cưa chia bảng thành bốn khối. Hàng là món hàng, cột là loại gói.](figs/01-vi.svg)

::: {.verse}
**Cỗ máy mắc ở cửa**

| Máy to, cửa thì nhỏ,
| Đẩy mãi vẫn đứng ì.
| Hay là đục tường nhỉ?
| Tường im, chẳng nói gì.
|
| Ông Edmund đi tới,
| Mang cưa, thước, bút chì.
| Đo đi rồi đo lại,
| Cưa bốn, lọt tức thì.
:::

## Vì sao dùng từng mảnh vẫn đủ

Đơn hàng đầu tiên đến: Làng Trên đặt 3 gói nhỏ, 1 gói lớn; Làng Dưới đặt 2 gói nhỏ, 4 gói lớn. Nếu còn nguyên, cỗ máy sẽ tính số mật ong trong một dòng:

$$2\cdot3+1\cdot1+1\cdot2+0\cdot4=9$$

Bây giờ hãy nhìn tổng này mà nhớ đến nhát cưa. Hai số hạng đầu chỉ cần khối $A$ và Làng Trên, cộng lại được 7. Hai số hạng sau chỉ cần khối $B$ và Làng Dưới, cộng lại được 2. Một tổng thì có thể tính làm hai phần, và ma trận khối dựa vào đúng điều ấy. Hai cỗ máy nhỏ làm riêng, cuối cùng có người cộng lại:

$$\begin{pmatrix}9\\12\end{pmatrix}=A\begin{pmatrix}3\\1\end{pmatrix}+B\begin{pmatrix}2\\4\end{pmatrix}=\begin{pmatrix}7\\4\end{pmatrix}+\begin{pmatrix}2\\8\end{pmatrix}$$

Nếu gọi hai nửa của đơn hàng là $\mathbf x$ và $\mathbf y$ thì đây là $A\mathbf x+B\mathbf y$. Với trà và đường cũng làm như vậy, dùng hai khối bên dưới là $0$ và $D$. Kết quả là 6 và 10.

![Hình 2. Tổng tính số mật ong được cắt làm hai. Mỗi phần thuộc về một khối.](figs/02-vi.svg)

Oliver cũng có giúp một tay. Trong lúc mọi người bận với cái cưa, cậu đem tờ đơn hàng ra cắt, và cắt ngay sau con số đầu tiên. Một mảnh giấy có số 3, mảnh kia có 1, 2 và 4. Cậu đưa mảnh thứ nhất vào khe của máy $A$. Máy $A$ chờ. Máy có hai cột nên cần hai con số, và cứ đứng đó kêu ro ro, cho đến khi cô bé Alice dán tờ giấy lại rồi cắt đúng chỗ giữa.

Quy tắc là thế, và cũng chỉ có một quy tắc: **các cột của máy và các hàng của thứ đưa vào phải được cắt ở cùng những chỗ như nhau.** Còn các hàng của máy cắt ở đâu cũng được. Nhát cắt ấy chỉ quyết định kết quả được chia ra thế nào.

![Hình 3. Bên trái, tờ giấy bị cắt sau số đầu tiên nên các mảnh không khớp. Bên phải, hai nhát cắt khớp nhau.](figs/03-vi.svg)

Khi các nhát cắt đã khớp, ta được phép coi các khối như những con số. Hai ma trận khối vẫn nhân theo lối hàng nhân cột quen thuộc:

$$\begin{pmatrix}A&B\\C&D\end{pmatrix}\begin{pmatrix}P&Q\\R&S\end{pmatrix}=\begin{pmatrix}AP+BR&AQ+BS\\CP+DR&CQ+DS\end{pmatrix}$$

Chỉ có một điều khối không giống số. Khối là ma trận, nên phải giữ thứ tự. Phải viết $AP$, không được đổi thành $PA$.

## Mảnh nhẹ tênh

Ba mảnh đã vào nhà kho. Oliver hết sức cẩn thận bê mảnh thứ tư, đặt xuống rồi mới nhận ra là mình có thể nhấc mảnh ấy bằng một ngón tay. Ô cửa sổ nào cũng ghi số 0. Cậu nghĩ ông Edmund bị người ta lừa.

Nhưng khối này nói gì? Hai hàng là trà và đường, hai cột là các gói của Làng Trên. Gói của Làng Trên không có trà cũng không có đường, vì trên ấy người ta uống sữa với mật ong. Một **khối 0** nghĩa là nhóm này không ảnh hưởng gì đến nhóm kia. Trên núi có đặt bao nhiêu gói đi nữa thì kho trà cũng chẳng vơi đi hộp nào.

![Hình 4. Ai ảnh hưởng đến cái gì. Từ Làng Trên không có mũi tên nào sang trà và đường, đó là khối 0.](figs/04-vi.svg)

Khối 0 thì chẳng ai phải tính. Chỉ cần nhớ trước đây khối ấy nằm ở đâu. Vậy là mảnh thứ tư được đem ra vườn, và lũ chim sẻ dọn vào ở.

Mùa đông thì còn dễ hơn nữa. Đường qua núi bị đóng, các gói cho Làng Dưới đành không có mật ong và phô mai. Khi ấy $B$ cũng bằng 0. Chỉ còn lại $A$ và $D$, mỗi khối một bên núi, và làng nào tính phần làng ấy, không phải chờ nhau. Dạng này gọi là **chéo khối**. Một bài toán lớn đã thành hai bài toán nhỏ.

| Dạng | Cho biết điều gì | Làm được gì |
|---|---|---|
| $\begin{pmatrix}A&0\\0&D\end{pmatrix}$ chéo khối | Hai nhóm không dính dáng gì đến nhau | Giải hai bài toán nhỏ cùng một lúc |
| $\begin{pmatrix}A&B\\0&D\end{pmatrix}$ tam giác khối | Ảnh hưởng chỉ đi một chiều | Giải phần dưới trước, phần trên sau |
| $\begin{pmatrix}A&B\\C&D\end{pmatrix}$ không có khối 0 | Nhóm nào cũng ảnh hưởng đến nhóm kia | Nhân theo khối được, nhưng không tách rời hai nhóm được |

## Đường về bắt đầu từ dưới

Một buổi tối, cả hai cửa hàng làm mất hết đơn. Họ chỉ còn biết đã lấy gì trong kho: 9 mật ong, 12 phô mai, 6 trà, 10 đường. Vậy đã gửi đi bao nhiêu gói? Đó là bốn phương trình với bốn ẩn. Nhưng hai phương trình dưới chỉ có các gói của Làng Dưới, nên Alice bắt đầu từ đó và dùng nghịch đảo của cỗ máy nhỏ $D$:

$$\begin{pmatrix}2&-1\\-1&1\end{pmatrix}\begin{pmatrix}6\\10\end{pmatrix}=\begin{pmatrix}2\\4\end{pmatrix}$$

Vậy Làng Dưới đã nhận 2 gói nhỏ và 4 gói lớn. Nhìn khối $B$ thì biết những gói ấy dùng hết 2 mật ong và 8 phô mai. Cô lấy 9 và 12 trừ đi 2 và 8, còn lại 7 và 4 là phần của Làng Trên. Nghịch đảo của $A$ đổi 7 và 4 thành 3 và 1. Đúng là đơn hàng của ngày đầu tiên.

![Hình 5. Tính Làng Dưới trước, bớt mật ong và phô mai của làng ấy, rồi mới đến Làng Trên.](figs/05-vi.svg)

Oliver muốn ghép đường về này thành một cỗ máy. Cậu lấy nghịch đảo của từng khối rồi đặt vào chỗ cũ của khối ấy. Với $A$ và $D$ thì đúng. Với $B$ thì sai. Máy của cậu bảo Làng Trên đã nhận 3 gói nhỏ và 13 gói lớn, mà chừng ấy thì cả đàn dê cũng ăn không xuể. Không ai cần xóa riêng việc của $B$. Cái cần xóa là phần Làng Dưới đã lấy ở kho trên. Muốn thế phải đi ngược qua $D$, đi tiếp qua $B$, trừ đi, rồi đi ngược qua $A$:

$$M^{-1}=\begin{pmatrix}A^{-1}&-A^{-1}BD^{-1}\\0&D^{-1}\end{pmatrix}$$

Hãy đọc góc trên từ phải sang trái, bạn sẽ gặp lại từng bước của Alice. Với những con số tối hôm ấy, $D^{-1}$ đổi 6 và 10 thành 2 và 4, $B$ đổi tiếp thành 2 và 8, rồi $A^{-1}$ đổi thành $-6$ và 14. Riêng 9 và 12 thì $A^{-1}$ đổi thành $-3$ và 15. Lấy hai số sau trừ hai số trước, ta được $-3+6=3$ và $15-14=1$, đúng như Alice đã tính. Công thức này dùng được khi hai khối vuông $A$ và $D$ khả nghịch, và chỉ khi đó thôi. Còn khối $B$ thì thế nào cũng được, thậm chí không cần vuông.

## Oliver và cầu thang xuống hầm

Khối có ích cả khi trong bảng chẳng có số 0 nào. Máy tính cất rất nhiều số trong một bộ nhớ lớn nhưng chậm, và chỉ giữ được một ít số trong bộ nhớ nhỏ nhưng nhanh. Ta thử chuyện này ở nhà. Bộ nhớ lớn là hầm nhà. Bộ nhớ nhỏ là cái bàn bếp. Giữa hai nơi là cầu thang, và trên cầu thang là Oliver với một cái khay chở được 16 con số.

Cần nhân hai bảng, mỗi bảng 8 hàng 8 cột. Nếu làm từng hàng một thì mỗi hàng của bảng thứ nhất cần đến *cả* bảng thứ hai, tức là 64 con số, bốn khay. Bàn bếp không đủ chỗ để giữ cả bảng lại, nên đến hàng sau lại phải bưng lên lần nữa. Riêng bảng thứ hai đã mất $8\cdot4=32$ chuyến. Bây giờ cắt cả hai bảng thành những ô gạch $4\times4$. Mỗi ô gạch vừa đúng một khay. Quy tắc nhân khối cho 8 phép nhân ô gạch, mỗi phép cần một ô gạch của bảng thứ hai. Vậy là 8 chuyến.

![Hình 6. Cùng một phép nhân ma trận, làm theo hàng và làm theo ô gạch. Số phép nhân như nhau, số chuyến thì khác.](figs/06-vi.svg)

Lần nào cũng có $8\cdot8\cdot8=512$ phép nhân. Oliver cứ mong được làm ít phép tính hơn, nên lúc đầu cậu hơi thất vọng. Rồi cậu ngồi xuống nghỉ, vì bây giờ đã có thì giờ để ngồi. Các chương trình nhân những ma trận lớn đều chia ô gạch vì lý do này.

## Con đường đã đi

![Hình 7. Từ nhát cưa đầu tiên đến những ô gạch.](figs/07-vi.svg)

Có thể cắt một ma trận mà không mất gì, miễn là các nhát cắt khớp nhau và thứ tự được giữ nguyên. Các mảnh thì dễ mang hơn, lại còn cho thấy cái gì phụ thuộc vào cái gì.

::: {.verse}
**Tám chuyến cầu thang**

| Số nằm dưới đáy hầm sâu,
| Mỗi hàng, cậu lại từ đầu xuống bưng.
| Ba hai lượt, mỏi cái lưng,
| Cắt thành ô nhỏ, bưng từng ô thôi.
| Đếm xem mấy lượt? Tám rồi!
| Phép nhân vẫn thế, được ngồi lâu hơn.
:::

Cỗ máy giờ nằm trong nhà kho, chia làm ba mảnh. Ông Edmund thích quá, gặp ai cũng kể. Sáng hôm sau, trên tấm thảm trước cửa có một trăm đơn hàng. Tất cả đều dùng cùng một cỗ máy, chỉ khác nhau ở những con số cuối cùng. Chẳng lẽ phải làm lại từ đầu đủ một trăm lần?

## Bí mật toán học

> Khi các hàng và các cột của một ma trận được chia thành nhóm, ta có một **ma trận khối**. Mỗi khối là một ma trận nhỏ hơn.
>
> **Phép nhân:** nếu các cột của ma trận thứ nhất được cắt ở cùng những chỗ như các hàng của ma trận thứ hai thì các khối nhân với nhau như những con số, hàng nhân cột, và giữ nguyên thứ tự các thừa số:
>
> $$\begin{pmatrix}A&B\\C&D\end{pmatrix}\begin{pmatrix}\mathbf x\\\mathbf y\end{pmatrix}=\begin{pmatrix}A\mathbf x+B\mathbf y\\C\mathbf x+D\mathbf y\end{pmatrix}$$
>
> **Tam giác khối:** nếu $C=0$, còn $A$ và $D$ vuông và khả nghịch, hãy giải $D\mathbf y=\mathbf g$ trước, rồi giải $A\mathbf x=\mathbf f-B\mathbf y$. Nghịch đảo là
>
> $$\begin{pmatrix}A&B\\0&D\end{pmatrix}^{-1}=\begin{pmatrix}A^{-1}&-A^{-1}BD^{-1}\\0&D^{-1}\end{pmatrix}$$
>
> **Chéo khối:** nếu $B$ cũng bằng $0$ thì hai phần là hai bài toán riêng.

Ở đây chữ hoa là các khối. Hai chữ $\mathbf x$ và $\mathbf y$ là hai phần của thứ đưa vào, $\mathbf f$ và $\mathbf g$ là phần trên và phần dưới của kết quả. Số 0 là một khối toàn số 0.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Khối | Một mảnh lọt qua cửa | Lùi ra xa để nhìn một ma trận lớn |
| Các nhát cắt khớp nhau | Máy hai cột thì đưa vào hai số | Nhân theo khối |
| $A\mathbf x+B\mathbf y$ | Hai máy nhỏ làm, một người cộng | Tính một tổng theo từng phần |
| Khối 0 | Không có mũi tên từ trên núi đến trà | Thấy cái gì không ảnh hưởng đến cái gì |
| Chéo khối | Mùa đông đường núi đóng | Giải hai bài toán nhỏ cùng lúc |
| Tam giác khối | Làng Dưới trước, Làng Trên sau | Giải ngược từ cuối lên |
| Ô gạch | Mỗi ô gạch một khay | Bớt số chuyến đến bộ nhớ chậm |

## Thử nghĩ xem

1. Hãy cắt $\begin{pmatrix}1&2&0\\3&4&0\\0&0&5\end{pmatrix}$ để có dạng chéo khối, rồi tìm nghịch đảo.
2. Một ma trận có 4 cột, được cắt thành 1 và 3. Các hàng của ma trận thứ hai phải cắt thế nào? Còn các cột của ma trận ấy thì sao?
3. Tính $\begin{pmatrix}I&B\\0&I\end{pmatrix}^2$ theo khối. Kết quả làm bạn nhớ đến món nào trong hộp đồ nghề của ông Edmund?

::: {.answers}
**Đáp án.** 1. Cắt sau hàng thứ hai và sau cột thứ hai. Hai khối là $\begin{pmatrix}1&2\\3&4\end{pmatrix}$ và $5$, mỗi khối có nghịch đảo riêng: $\begin{pmatrix}-2&1\\\frac32&-\frac12\end{pmatrix}$ và $\frac15$. Các chỗ còn lại là số 0. 2. Các hàng cũng phải cắt thành 1 và 3. Các cột thì cắt thế nào cũng được, không cắt cũng được. 3. $\begin{pmatrix}I&2B\\0&I\end{pmatrix}$. Giống món thứ ba, món cộng bội của một hàng vào hàng khác: dùng hai lần thì cộng gấp đôi. Ở đây "bội" là cả một khối.
:::

## Ghi chú lịch sử

**Sáu mươi tư nghìn người ngồi tính.** Năm 1922, Lewis Fry Richardson tưởng tượng ra một nhà máy thời tiết. Đó là một gian phòng như nhà hát, trên tường vẽ bản đồ địa cầu. Trong phòng có $64\,000$ người ngồi tính, mỗi nhóm lo thời tiết trên mảnh bản đồ của mình. Người chỉ huy đứng trên một cây cột cao. Vùng nào tính nhanh hơn những vùng khác, ông rọi vào đó một luồng sáng hồng. Vùng nào chậm, ông rọi một luồng sáng xanh. Đây chính là tính toán theo khối, từ thời chưa có máy tính nào làm nổi việc này.

**Bớt đi lại.** Trong sách hướng dẫn dùng LAPACK có một bảng đo tốc độ. Trên một máy tính thời ấy, với ma trận cấp 1000, việc nhân một ma trận với một vector đạt 210 triệu phép tính mỗi giây. Việc nhân hai ma trận, vốn chia khối được, đạt 555 triệu. Theo cuốn sách, tốc độ bị giới hạn bởi việc chuyển số giữa các tầng bộ nhớ. Chuyện này thì Oliver cũng nói được.

*Nguồn: L. F. Richardson, Weather Prediction by Numerical Process, 1922, trang 219 và 220. LAPACK Users' Guide, mục "The BLAS as the Key to Portability", bảng 3.1.*
