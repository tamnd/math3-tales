---
title: Sinh vật sống trong một trăm chiều
form: 2
---

Từ sau bữa tối, Oliver đi tìm chiều thứ tư, và cậu đã lục cả phía sau ghế sô pha. Đây không phải buổi chiều ngày thứ Tư, vì buổi chiều ấy cứ ngồi chờ là nó đến. Trong căn phòng, ba con số cho biết một vật ở đâu: tới trước bao nhiêu, sang ngang bao nhiêu, lên cao bao nhiêu. Vậy con số thứ tư, cậu nghĩ, phải là một lối đi thứ tư, và ai đó đã cất ở chỗ chẳng mấy khi quét bụi. Cậu chui ra với một chiếc khuy áo, nửa cái bánh quy và con mèo.

Cậu có lý do để vội. Sáng nay giáo sư Abel đã bắt tay một sinh vật sống trong một trăm chiều, và nó vẫn còn ở trong nhà. Giáo sư có một tờ giấy ghi đủ một trăm con số của nó, và cô bé Alice ngồi bên lò sưởi đọc to lên. Số thứ nhất là 138, chiều cao tính bằng xentimét. Số thứ hai là 34, cỡ giày. Số thứ ba là 4, số miếng bánh ngọt ăn lúc uống trà. Số thứ tư là 1, số cái bàn làm đổ trong tuần. Oliver từ từ quay sang nhìn tấm gương trên lò sưởi.

![Hình 1. Cuộc tìm kiếm sau ghế sô pha, và tờ giấy có một trăm con số.](figs/01-vi.svg)

::: {.verse}
**Phía sau ghế sô pha**

| Tìm hoài chiều thứ tư đâu,
|     Dưới gầm, sau ghế, từ lâu bụi dày.
| Chiếc khuy, nửa bánh quy này,
|     Con mèo phủ bụi ngủ ngay ở trong.
|
| Trỏ lên, trỏ xuống, trỏ vòng,
|     Ngón tay hết chỗ, mà không thấy gì.
| Có chiều nào trốn mà đi,
|     Chỉ thêm một số mà ghi cuối hàng.
:::

Vậy sinh vật ấy chính là Oliver. Nhưng nếu không ai chỉ tay được về hướng thứ tư thì hướng ấy dùng để làm gì? Và những mũi tên chẳng ai vẽ nổi thì có cộng, có đo, có so sánh được không?

## Danh sách có n chỗ

Alice lấy một quả táo trong bát và tả bằng năm con số:

| | Khối lượng (g) | Bề ngang (cm) | Đường (g) | Độ chua, 0 đến 10 | Độ đỏ, 0 đến 100 |
|---|---:|---:|---:|---:|---:|
| Quả táo | 150 | 7 | 12 | 3 | 80 |

Đó là bộ số $(150;7;12;3;80)$. Tập hợp mọi bộ $n$ số thực, xếp theo một thứ tự cố định, ký hiệu là $\mathbb R^n$, còn $n$ gọi là **số chiều** của $\mathbb R^n$. Quả táo, tả như trên, là một điểm trong $\mathbb R^5$. Tờ giấy là $\mathbb R^2$, căn phòng là $\mathbb R^3$, vì ở đó hai hay ba con số là đủ để biết một điểm nằm đâu.

Vậy số chiều chỉ đếm xem một bộ có bao nhiêu con số. Trong $\mathbb R^3$ của căn phòng, ba con số là ba lối đi. Nhưng con số thứ tư của quả táo là độ chua, mà chẳng ai lấy ngón tay chỉ vào độ chua được. Oliver đi tìm một chỗ trong phòng, còn thứ cậu tìm lại là một chỗ trong danh sách.

Một bức ảnh đen trắng nhỏ, có 100 hàng, mỗi hàng 100 chấm, cho ta một con số về độ sáng của từng chấm. Cả bức ảnh là một vector trong $\mathbb R^{10000}$. Chỉ cần mọi người thống nhất với nhau về thứ tự các chấm.

![Hình 2. Bức hình con mèo có 8 hàng, mỗi hàng 8 chấm, là một bộ 64 con số.](figs/02-vi.svg)

"Không phải vector nào cũng là mũi tên," Alice nói. "Mũi tên chỉ là cách đầu tiên để ta học nhìn ra một vector."

## Những tờ giấy đi chợ

Danh sách có thể dài, nhưng có tính toán được như với mũi tên không? Giáo sư còn giữ giấy đi chợ của ba ngày. Mỗi tờ là một vector trong $\mathbb R^4$, và thứ tự lúc nào cũng là táo, bánh mì, pho mát, sữa:

| | Táo (quả) | Bánh mì (ổ) | Pho mát (miếng) | Sữa (chai) | Số tiền |
|---|---:|---:|---:|---:|---:|
| Giá mỗi thứ | 0,50 | 2 | 4,50 | 1,25 | |
| Thứ Hai | 4 | 1 | 2 | 3 | 16,75 |
| Thứ Ba | 6 | 0 | 1 | 2 | 10,00 |
| Thứ Tư | 3 | 2 | 2 | 5 | 20,75 |
| Cả ba ngày | 13 | 3 | 5 | 10 | 47,50 |

Muốn cộng hai bộ số, ta cộng từng chỗ một. Muốn nhân với một số, ta nhân từng thành phần. Vẫn là quy tắc của mũi tên có hai thành phần. **Tích vô hướng** cũng giữ nguyên: nhân các thành phần cùng chỗ rồi cộng tất cả lại. Lấy bảng giá nhân với tờ giấy ngày thứ Hai, ta được

$$0{,}50\cdot4+2\cdot1+4{,}50\cdot2+1{,}25\cdot3=16{,}75$$

Đó là tiền chợ ngày thứ Hai. Vậy tích vô hướng không chỉ dùng cho góc vuông. Mỗi thành phần của bộ này cho biết thành phần cùng chỗ của bộ kia được tính nặng đến đâu.

Tiền của ba ngày cộng lại là $16{,}75+10+20{,}75=47{,}50$. Cộng ba tờ giấy trước rồi mới tính tiền, ta cũng được 47,50. Đây không phải chuyện tình cờ. Ở mỗi chỗ là giá nhân với tổng của ba con số, và ở đó ta khai triển dấu ngoặc như xưa nay vẫn làm. Cũng theo cách ấy, mọi quy tắc cũ về phép cộng, phép nhân với một số và tích vô hướng đều theo ta sang $\mathbb R^n$. Chứng minh của chúng xét lần lượt từng thành phần và chỉ dùng quy tắc tính với các con số. Không chỗ nào hỏi có tất cả bao nhiêu thành phần.

![Hình 3. Cộng ba danh sách, theo từng chỗ một.](figs/03-vi.svg)

## Độ dài và góc khi không có hình vẽ

Trong mặt phẳng, độ dài của mũi tên tính theo định lý Pythagoras. Trong căn phòng, ta dùng Pythagoras hai lần: lần đầu cho đường chéo của sàn nhà, lần sau cho đường chéo ấy và chiều cao. Với bốn con số, không ai vẽ được tam giác tiếp theo. Vì thế người ta giữ nguyên quy tắc và gọi kết quả là **độ dài**:

$$\|\mathbf x\|=\sqrt{x_1^2+x_2^2+\dots+x_n^2}$$

Mũi tên $(1;1;1;1)$ có độ dài $\sqrt4=2$. Khoảng cách giữa hai bộ số là độ dài của hiệu hai bộ ấy.

**Góc** thì lấy từ tích vô hướng, như trong mặt phẳng:

$$\cos\theta=\frac{\mathbf x\cdot\mathbf y}{\|\mathbf x\|\,\|\mathbf y\|}$$

Cả hai bộ số đều phải khác $\mathbf 0$, vì không chia cho 0 được. Còn một điều nữa phải cẩn thận. Côsin không bao giờ lớn hơn 1 hay nhỏ hơn −1, mà chẳng ai hứa trước rằng phân số lập từ những bộ số dài cũng thế. Người đứng ra bảo đảm là bất đẳng thức Cauchy-Schwarz, $|\mathbf x\cdot\mathbf y|\le\|\mathbf x\|\,\|\mathbf y\|$.

Lý do vẫn là sợi dây và cái bóng. Bóng của $\mathbf x$ trên $\mathbf y$ là $t\,\mathbf y$ với $t=\frac{\mathbf x\cdot\mathbf y}{\|\mathbf y\|^2}$, phần còn lại là $\mathbf x-t\,\mathbf y$. Khai triển bình phương độ dài của phần còn lại, ta được $\|\mathbf x\|^2-\frac{(\mathbf x\cdot\mathbf y)^2}{\|\mathbf y\|^2}$. Mà bình phương độ dài là một tổng các bình phương nên không bao giờ âm. Vậy $(\mathbf x\cdot\mathbf y)^2$ không bao giờ lớn hơn $\|\mathbf x\|^2\|\mathbf y\|^2$, và lấy căn hai vế thì được bất đẳng thức. Không bước nào cần biết bộ số dài bao nhiêu, nên bất đẳng thức đúng trong mọi $\mathbb R^n$.

Với ngày thứ Hai và ngày thứ Tư, tích vô hướng là 33, bình phương hai độ dài là 30 và 42. Bình phương độ dài của phần còn lại là $30-\frac{33^2}{42}\approx4{,}07$, đúng là không âm. Côsin là $33/\sqrt{30\cdot42}\approx0{,}93$, và góc khoảng 22°. Góc nhỏ cho biết hai ngày ấy mua các thứ theo tỉ lệ gần giống nhau, dù một giỏ có thể đầy hơn. Hai giỏ $(4;0;2;0)$ và $(0;1;0;3)$ thì chẳng có món nào chung. Tích vô hướng của chúng bằng 0, và hai bộ số ấy vuông góc.

Tổng của hai bộ số luôn nằm trong cùng một mặt phẳng với chúng, dù chúng dài đến đâu. Vì vậy ta vẫn vẽ được hai mũi tên và góc giữa chúng lên giấy:

![Hình 4. Ngày thứ Hai và ngày thứ Tư, vẽ trong mặt phẳng chứa cả hai.](figs/04-vi.svg)

Nhưng đừng tin hình vẽ trong mọi chuyện. Trong hình vuông, đường chéo tạo với cạnh một góc 45°. Trong $\mathbb R^4$, đường chéo $(1;1;1;1)$ có độ dài 2. Tích vô hướng của đường chéo với cạnh $(1;0;0;0)$ là 1, nên côsin bằng $\tfrac12$ và góc bằng 60°. Trong $\mathbb R^{100}$, đường chéo có độ dài 10, côsin bằng $\tfrac1{10}$ và góc khoảng 84°. Ở đó mỗi cạnh chỉ góp một phần nhỏ vào đường chéo rất dài.

![Hình 5. Đường chéo và một cạnh khi có 2, 3, 4 và 100 chiều.](figs/05-vi.svg)

## Thế nào là gần?

Bây giờ Oliver muốn biết trong bát, quả nào giống quả táo của cậu nhất. Alice tả thêm hai quả nữa rồi tính khoảng cách:

| | Bộ số | Khoảng cách đến quả táo | Khi khối lượng tính bằng kg |
|---|---|---:|---:|
| Quả táo | $(150;7;12;3;80)$ | 0 | 0 |
| Quả táo khác | $(220;8;12;3;75)$ | 70 | 5 |
| Quả chanh vàng | $(150;6;3;9;20)$ | 61 | 61 |

Tính bằng gam thì quả chanh gần quả táo hơn cả quả táo kia. Oliver cắn thử quả chanh cho chắc, rồi im lặng một lúc lâu. Phép tính không sai. Nhưng trong đó, nặng hơn 70 gam bị tính ngang với đỏ hơn 70 bậc. Đổi sang kilôgam, chừng ấy chỉ còn là 0,07, và khi đó quả táo kia mới là quả gần nhất.

![Hình 6. Vẫn ba quả ấy, với hai đơn vị khối lượng.](figs/06-vi.svg)

Khoảng cách giữa hai bộ số phụ thuộc vào đơn vị đo. Trước khi so sánh, ta phải quyết định mỗi thành phần được tính nặng đến đâu. Làm xong việc ấy thì khoảng cách rất có ích. Máy tính tìm những bức ảnh, bài hát, văn bản giống nhau theo cách này: mỗi thứ là một bộ số dài, và máy tìm những bộ số có khoảng cách nhỏ hoặc góc nhỏ.

## Phương trình như bức tường, và phép nhân ở lại nhà

Những giỏ nào có giá đúng bằng 10? Ta tìm các bộ số $\mathbf x$ trong $\mathbb R^4$ thỏa

$$0{,}50\,x_1+2\,x_2+4{,}50\,x_3+1{,}25\,x_4=10$$

Giỏ ngày thứ Ba là một giỏ như thế, năm ổ bánh mì cũng vậy. Trong $\mathbb R^2$, một phương trình kiểu này cho một đường thẳng, trong $\mathbb R^3$ cho một mặt phẳng. Trong $\mathbb R^n$, tập hợp ấy gọi là **siêu phẳng**. Bảng giá là vector pháp tuyến của siêu phẳng. Thật vậy, nếu hai giỏ có cùng giá thì hiệu của chúng có giá bằng 0, nên hiệu ấy vuông góc với bảng giá. Siêu phẳng còn chứa cả những bộ có số âm. Chúng vẫn thỏa phương trình, chỉ là không ai xách được giỏ như thế về nhà.

Có một thứ không đi theo được. Tích có hướng lấy hai mũi tên khác phương trong $\mathbb R^3$ và cho một mũi tên vuông góc với cả hai. Ở đó, không kể độ dài và dấu, chỉ có một mũi tên như thế. Trong $\mathbb R^4$, cả $(0;0;1;0)$ lẫn $(0;0;0;1)$ đều vuông góc với $(1;0;0;0)$ và với $(0;1;0;0)$, mọi tổ hợp của chúng cũng thế. Hai mũi tên ban đầu không còn chọn ra được một hướng duy nhất.

## Con đường đã đi

![Hình 7. Từ một danh sách đến siêu phẳng.](figs/07-vi.svg)

Con mèo đã chui về phía sau ghế sô pha. Alice viết lên mặt sau tờ giấy có một trăm con số:

::: {.verse}
**Những gì đi theo**

| Danh sách dài trăm chỗ,
| Số cùng chỗ cộng nhau.
| Luật nào xưa vẫn đúng,
| Thêm chiều, chẳng sai đâu.
|
| Bình phương rồi cộng hết,
| Lấy căn, được độ dài.
| Góc tính theo côsin,
| Chẳng cần mượn thước ai.
|
| Riêng tích có hướng ấy
| Ở lại với ba chiều.
| Bốn chiều thì rộng quá,
| Mũi vuông góc thật nhiều.
|
| Gam hay là kilô,
| Hỏi trước rồi hãy so.
| Chanh gần hay chanh xa
| Là tùy theo cách đo.
:::

Giáo sư Abel bắt tay sinh vật ấy một lần nữa, tay nó vẫn còn dính chút nước chanh. Rồi ông hẹn hai bạn nhỏ sáng mai lên gác xép. Ở đó có ba ngọn đèn, một con kiến và một cây đèn pin, và mọi điều đã học về mũi tên đều có thể tự tay làm thử. Liệu tất cả có đúng không?

## Bí mật toán học

> **Không gian** $\mathbb R^n$ là tập hợp mọi bộ $\mathbf x=(x_1;\dots;x_n)$ gồm $n$ số thực. **Số chiều** của $\mathbb R^n$ là $n$.
>
> **Tổng, tích với một số và tích vô hướng:** $\mathbf x+\mathbf y=(x_1+y_1;\dots;x_n+y_n)$, $c\,\mathbf x=(cx_1;\dots;cx_n)$ và $\mathbf x\cdot\mathbf y=x_1y_1+\dots+x_ny_n$. Chúng có cùng các quy tắc như trong mặt phẳng.
>
> **Độ dài, khoảng cách và góc:** $\|\mathbf x\|=\sqrt{\mathbf x\cdot\mathbf x}$, khoảng cách là $\|\mathbf x-\mathbf y\|$, và $\cos\theta=\dfrac{\mathbf x\cdot\mathbf y}{\|\mathbf x\|\,\|\mathbf y\|}$ khi $\mathbf x\neq\mathbf 0$ và $\mathbf y\neq\mathbf 0$. Định nghĩa góc như vậy được là nhờ **bất đẳng thức Cauchy-Schwarz** $|\mathbf x\cdot\mathbf y|\le\|\mathbf x\|\,\|\mathbf y\|$.
>
> **Siêu phẳng:** mọi $\mathbf x$ trong $\mathbb R^n$ thỏa $\mathbf n\cdot\mathbf x=d$, trong đó vector pháp tuyến $\mathbf n$ khác $\mathbf 0$.
>
> **Tích có hướng** của hai vector, như ta đã biết, chỉ có trong $\mathbb R^3$.

Chữ $n$ chỉ một số nguyên bất kỳ từ 1 trở lên. Dấu ba chấm nghĩa là "cứ thế cho đến thành phần cuối cùng". Chữ $n$ mảnh là một con số, còn chữ $\mathbf n$ đậm là một vector, vector pháp tuyến.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| $\mathbb R^n$ | Đoàn tàu có n toa | Tả quả táo, bức ảnh hay một con người bằng một vector |
| Số chiều | Danh sách có bao nhiêu con số | Biết rằng đó không phải một chỗ trong phòng |
| Tích vô hướng | Bảng giá và tờ giấy đi chợ | Tính tiền, hoặc cho mỗi thành phần nặng nhẹ khác nhau |
| Độ dài và góc | Pythagoras với nhiều bình phương hơn | So sánh hai bộ số |
| Đơn vị đo | Quả chanh tính bằng gam và bằng kilôgam | Quyết định trước mỗi thành phần được tính nặng đến đâu |
| Siêu phẳng | Mọi giỏ có giá 10 | Nhìn một phương trình như một tập hợp có vector pháp tuyến |

## Thử nghĩ xem

1. Một trạm khí tượng cứ mỗi giờ lại ghi nhiệt độ, sức gió, lượng mưa và áp suất không khí. Danh sách của cả một ngày nằm trong $\mathbb R^n$ nào?
2. Hai tờ giấy đi chợ tạo với nhau góc 0°. Chúng giống nhau ở điểm nào, và có thể khác nhau ở điểm nào?
3. Khoảng cách từ $(1;2;3;4)$ đến $(1;2;3;9)$ là bao nhiêu? Vì sao nhìn là biết, chẳng cần lấy căn?

::: {.answers}
**Lời giải.** 1. Mỗi giờ có 4 con số, một ngày có 24 giờ, tất cả là 96 con số. Danh sách nằm trong $\mathbb R^{96}$, nếu thứ tự đã cố định. 2. Tờ này là bội dương của tờ kia. Tỉ lệ các món giống nhau, nhưng một giỏ có thể đầy hơn, chẳng hạn gấp đôi. 3. Khoảng cách là 5. Hai bộ số chỉ khác nhau ở chỗ cuối, và căn của $5^2$ là 5.
:::

## Ghi chú lịch sử

**Em bé có $30\,976$ con số.** Năm 1957, Russell Kirsch cùng các đồng nghiệp ở Cục Tiêu chuẩn Quốc gia Hoa Kỳ đưa một bức ảnh vào máy tính. Trong ảnh là Walden, con trai của Kirsch, mới ba tháng tuổi. Một cỗ máy có trống quay đọc bức ảnh theo từng chấm. Mỗi cạnh có 176 chấm, tất cả là $176\cdot176=30\,976$. Với máy tính, bức ảnh là một danh sách, và thế là em bé trở thành một vector trong không gian $30\,976$ chiều.

*Nguồn: National Institute of Standards and Technology, Fiftieth Anniversary of First Digital Image Marked, 2007.*

**Danh sách gửi cho người ở rất xa.** Ngày 16 tháng 11 năm 1974, kính viễn vọng vô tuyến ở Arecibo gửi một thông điệp về phía một đám sao cách ta khoảng $25\,000$ năm ánh sáng. Đó là một danh sách có 1679 thành phần, mỗi thành phần là 0 hoặc 1. Ai nhận được cũng chỉ biết thứ tự của chúng. Nhưng $1679=23\cdot73$, và cả hai đều là số nguyên tố. Vì vậy không có mấy cách xếp danh sách thành hình chữ nhật, và khi xếp mỗi hàng 23 số thì hiện ra một bức hình, trong đó có một con người nhỏ xíu. Một bức hình đã thành vector, và vector lại có thể trở về thành bức hình.

*Nguồn: Cornell Chronicle, ngày 12 tháng 11 năm 1999, về thông điệp Arecibo.*
