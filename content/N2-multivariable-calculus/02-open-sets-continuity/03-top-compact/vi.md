---
title: Đàn cừu phải chen chúc
form: 2
quote: "Tôi chỉ xin một bước để đứng cho thoáng. Người ta bảo bước ấy đã có bốn mươi con khác xin trước."
by: "Con cừu số 12 trong một giấc mơ"
---

Đêm thứ ba, bác chăn cừu mơ thấy mình có vô số cừu. Chúng nối đuôi nhau đi qua cổng, con nào cũng có một con số sơn trên lưng, và con nào cũng đòi đúng một điều: không con cừu nào khác được đứng cách nó dưới một bước.

Bác giật mình tỉnh dậy, thắp đèn lên. Ban ngày bác có mười bảy con cừu, còn đồng cỏ thì tròn, hàng rào cách cọc giữa $100$ bước. "Mười bảy con thì chẳng sao," bác nói lúc ăn sáng. "Nhưng trong mơ có con nào đó bắt đầu la lên. Bác muốn biết nó mang số mấy."

Oliver nghe rất nghiêm túc, như với mọi điều cậu nghe được trong bữa sáng. Đồng cỏ nằm gọn trong một hình vuông cạnh $200$ bước. Cậu chia hình vuông này thành những ô vuông nhỏ cạnh nửa bước. Có tất cả $400\cdot400$ ô, tức là 160 000 ô. Trong một ô, hai chỗ xa nhau nhất là hai góc đối diện, cách nhau $\sqrt{\frac14+\frac14}\approx0{,}71$ bước. Vậy hai con cừu cùng đứng trong một ô sẽ cách nhau chưa đến một bước. Mỗi ô chỉ chứa được nhiều nhất một con, và chậm nhất đến con số 160 001 là không còn khoảng trống.

![Hình 1. Hình vuông bao quanh đồng cỏ được chia thành những ô nhỏ. Hai chỗ trong cùng một ô cách nhau nhiều nhất 0,71 bước.](figs/01-vi.svg)

Nếu đàn cừu chỉ đòi một phần mười bước thì ô phải nhỏ hơn và nhiều hơn, nhưng vẫn là hữu hạn ô. Dù đòi khoảng cách nào, vô số con cừu cũng không thể cùng được toại nguyện. Thế nào cũng có hai con đứng gần nhau hơn thế.

## Hai con chưa phải là một đám

Alice cũng có một câu hỏi tương tự, giữ từ chiều hôm trước. Chiều ấy, con dê đeo chuông lang thang trong sương, và tiếng chuông của nó không theo quy luật nào. Chỉ biết một điều: không tiếng nào vang lên từ bên ngoài hàng rào. Sau giấc mơ kia thì chắc chắn có hai tiếng chuông vang lên ở hai chỗ gần như trùng nhau. Nhưng ngày mai có thể là hai tiếng khác, ở một góc khác. Alice muốn nhiều hơn. Cô muốn có một chỗ duy nhất mà các tiếng chuông dồn về, sao cho mỗi vòng tròn quanh chỗ ấy, nhỏ đến mấy, cũng chứa vô số tiếng chuông. Trong toán học, một chỗ như thế gọi là một **điểm tụ**.

Ở truyện trước, ta gọi một danh sách vô tận các chỗ là một dãy. Giữ lại vô số chỗ trong đó, theo đúng thứ tự cũ, ta được một dãy con. Vậy câu hỏi của cô là: nếu cả dãy tiếng chuông ở trong hàng rào thì có phải bao giờ cũng có một dãy con có giới hạn không?

Cô đã vẽ bản đồ trên một tờ giấy vuông, cọc giữa nằm ở chính giữa tờ giấy. Tờ giấy ứng với một hình vuông cạnh $256$ bước, đủ chỗ cho cả đồng cỏ, và mỗi tiếng chuông là một chấm. Cô gấp đôi tờ giấy, rồi gấp đôi lần nữa theo chiều kia. Lúc mở ra, hai nếp gấp chia bản đồ thành bốn phần tư, mỗi phần là một hình vuông cạnh $128$ bước.

![Hình 2. Một trăm tiếng chuông đầu tiên của buổi chiều thứ ba, và bản đồ sau hai nếp gấp đầu.](figs/02-vi.svg)

Oliver đếm một trăm tiếng chuông đầu tiên. Phần tây nam có $42$ tiếng, phần đông bắc có $41$, hai phần còn lại có $9$ và $8$ tiếng. Cậu đã toan tuyên bố phía tây nam thắng cuộc. Nhưng một trăm tiếng chuông chẳng nói gì được về vô số tiếng. Biết đâu ngày mai con dê dọn sang phía đông nam rồi ở hẳn bên đó.

Có một điều chắc chắn mà không cần đếm. Nếu phần tư nào cũng chỉ có hữu hạn tiếng chuông thì cả bản đồ cũng chỉ có hữu hạn tiếng. Vậy ít nhất một phần tư phải có vô số tiếng chuông, và ta gọi đó là một phần tư **nhộn nhịp**. Có thể hai phần cùng nhộn nhịp, có thể cả bốn. Alice chỉ cần một. Giả sử đó là phần đông bắc. Cô giữ phần này và quên ba phần kia đi.

Rồi cô làm y như vậy với phần ấy. Nó cũng là một hình vuông như tờ giấy, chỉ nhỏ hơn, và cũng có vô số tiếng chuông. Vậy trong bốn phần tư của nó lại có một phần nhộn nhịp, trong bốn phần tư của phần này lại có một phần nhộn nhịp nữa, và việc ấy không bao giờ phải dừng.

![Hình 3. Hình vuông nào cũng được vẽ to bằng cả tờ giấy, phần tư nhộn nhịp của nó được tô màu. Hình vuông tiếp theo chính là phần tư ấy.](figs/03-vi.svg)

| Sau số lượt này | Cạnh của hình vuông nhộn nhịp | Khoảng cách dài nhất trong đó, tức đường chéo |
|---:|---:|---:|
| 1 | 128 | khoảng 181 |
| 2 | 64 | khoảng 90,5 |
| 3 | 32 | khoảng 45,3 |
| 8 | 1 | khoảng 1,41 |
| 12 | 1/16 | khoảng 0,09 |

Theo Pythagoras, đường chéo bằng $\sqrt2$ lần cạnh, mà cạnh thì mỗi lượt lại giảm một nửa. Vậy các hình vuông nhỏ đến mức nào ta đòi cũng được.

Ở đây phải nói cho thật. Chỉ nhìn một khúc của danh sách thì không ai biết phần tư nào nhộn nhịp. Trong các hình vẽ, ta đoán theo những tiếng chuông đầu tiên. Lập luận chỉ bảo rằng lúc nào cũng có một phần tư nhộn nhịp, và như thế là đủ.

## Mỗi hình vuông lấy một tiếng

Bây giờ Alice chọn các tiếng chuông. Trong hình vuông nhộn nhịp thứ nhất, cô lấy tiếng số $5$. Trong hình thứ hai, cô muốn một tiếng có số lớn hơn, và chắc chắn là có: vô số tiếng vang lên từ hình vuông này, mà chỉ có năm tiếng mang số từ $5$ trở xuống. Cô lấy tiếng số $7$. Trong hình thứ ba cô lấy tiếng $11$, rồi lần lượt đến tiếng $16$, tiếng $67$, tiếng $114$, mỗi lần một tiếng ở hình vuông kế tiếp, và lần nào cũng là tiếng vang lên sau.

![Hình 4. Các hình vuông nhộn nhịp nằm lồng trong nhau. Hình nào cũng nhộn nhịp, hình càng nhỏ thì màu càng đậm. Ở mỗi hình Alice lấy một tiếng chuông, số thứ tự lớn dần.](figs/04-vi.svg)

Những tiếng được chọn có giới hạn không? Các hình vuông nằm lồng trong nhau. Vì vậy mọi tiếng cô chọn từ hình thứ ba trở đi đều nằm trong hình thứ ba, và hai tiếng bất kỳ trong số ấy cách nhau nhiều nhất $45{,}3$ bước. Mọi tiếng chọn từ hình thứ mười hai trở đi cách nhau không quá $0{,}09$ bước. Ở truyện 2.2 ta gọi đó là một dãy Cauchy. Mà dãy như thế thì có giới hạn, dù không ai gọi được tên giới hạn ấy. Hình vuông nào cũng có đủ biên, nên là tập đóng, và vì vậy giữ lại giới hạn này. Không có chỗ thứ hai nào nằm trong tất cả các hình vuông: hai chỗ khác nhau thì cách nhau một khoảng nào đó, mà đường chéo sớm muộn cũng ngắn hơn khoảng ấy.

Vậy câu trả lời cho Alice là có. Một tập hợp gọi là **bị chặn** nếu có một vòng tròn, có thể rất lớn, bao được cả tập hợp. Một dãy là bị chặn nếu các điểm của dãy lập thành một tập hợp bị chặn. Mọi dãy bị chặn đều có một dãy con hội tụ. Đó là định lý **Bolzano-Weierstrass**. Dãy không cần phải có quy luật.

Có thể có nhiều hơn một chỗ dồn về. Buổi chiều thứ hai, con dê đi qua đi lại giữa cây sồi và cây táo. Khi ấy có hai phần tư nhộn nhịp. Chọn phần này, Alice sẽ đến cây sồi. Chọn phần kia, cô sẽ đến cây táo.

::: {.verse}
**Đàn cừu trong mơ**

| Trong mơ cừu kéo thành hàng,
| Con nào cũng muốn thênh thang một mình.
| Bác chia ô cỏ phân minh,
| Mỗi ô một chú, vừa xinh, đứng yên.
| Ô đầy, cừu vẫn vào liền,
| Bác kêu: "Hết chỗ!" Cừu hiền cứ chen.
| Giật mình tỉnh dậy, thắp đèn,
| Đàn cừu mười bảy nằm men bờ rào.
:::

## Oliver không cần gấp giấy

Oliver không thích gấp giấy, vì cậu gấp lần nào cũng lệch. Cậu nhớ rằng một dãy điểm hội tụ khi cả hai tọa độ hội tụ, nên cậu muốn xét từng số một. Các số của Alice, tức là số bước về phía đông, đều nằm giữa $-100$ và $100$. Cậu chia đôi đoạn này, rồi lại chia đôi, lần nào cũng giữ một nửa nhộn nhịp. Trong mỗi nửa giữ lại, cậu lấy một tiếng chuông, tiếng sau có số thứ tự lớn hơn tiếng trước. Thế là cậu có vô số tiếng chuông với số thứ nhất hội tụ. Số bước về phía bắc cũng xét được như vậy.

Cậu thử với một con dê dễ tính, chỉ đi qua đi lại giữa $(40;\ 30)$ và $(-40;\ -30)$. Với phía đông, cậu giữ các tiếng số chẵn, và số thứ nhất tiến đến $40$. Với phía bắc, cậu làm lại từ cả danh sách, giữ các tiếng số lẻ, và số thứ hai tiến đến $-30$. Lòng đầy hy vọng, cậu ôm cỏ khô đến $(40;\ -30)$. Chỗ ấy cách một nơi của con dê $60$ bước, cách nơi kia $80$ bước, và con dê chưa từng đặt chân tới.

![Hình 5. Bên trái: lấy phía đông của những tiếng này ghép với phía bắc của những tiếng kia thì được một chỗ chưa ai từng đến. Bên phải: trước hết một dải hẹp, sau đó chỉ chọn các tiếng trong dải ấy.](figs/05-vi.svg)

Cả hai lần cậu đều chọn từ toàn bộ danh sách, nên số phía đông lấy từ những tiếng chuông này, số phía bắc lại lấy từ những tiếng chuông khác. Lần thứ hai chỉ được chọn trong những tiếng còn lại sau lần thứ nhất. Số phía đông vẫn giữ giới hạn của nó, vì mọi dãy con của một dãy hội tụ đều có cùng giới hạn. Với những chỗ có ba con số thì cần ba lượt, có $n$ con số thì cần $n$ lượt. Vậy định lý đúng trong mọi $\mathbb R^n$.

## Chỗ dồn về có thuộc đồng cỏ không?

Có một chỗ mà các tiếng chuông dồn về. Nhưng chỗ ấy có thuộc đồng cỏ không? Buổi chiều đầu tiên, chuông tiến đến cây cọc của con dê ở $(60;\ 80)$, ngay trên hàng rào. Mọi dãy con cũng tiến đến đó. Nếu đồng cỏ không kể rào thì chỗ dồn về lại nằm ngoài tập hợp.

Một tập hợp $K$ gọi là **compact** nếu mọi dãy trong $K$ đều có một dãy con với giới hạn thuộc $K$. Ngoài đời, từ tiếng Anh ấy dùng cho những đồ vật nhỏ gọn. Trong toán học, một tập compact có thể rộng bằng cả một nước. Điều quan trọng là không dãy tiếng chuông nào thoát ra được. Đến truyện 2.5, ta sẽ cần điều này để tìm ra chỗ cao nhất.

| Tập hợp | Bị chặn? | Đóng? | Một dãy tiếng chuông thoát được | Compact? |
|---|---|---|---|---|
| Đồng cỏ tròn kể cả rào | có | có | không có | có |
| Đồng cỏ tròn không kể rào | có | không | dãy của buổi chiều đầu tiên, giới hạn $(60;\ 80)$ | không |
| Lối đi về phía đông, dài vô tận | không | có | tiếng thứ $k$ ở $(k;\ 0)$ | không |
| Một bờ giậu cong: mọi chỗ có $xy=100$ và $x>0$ | không | có | tiếng thứ $k$ ở $(k;\ 100/k)$ | không |
| Chỉ một cây cọc | có | có | không có | có |

![Hình 6. Năm tập hợp, và những dãy tiếng chuông thoát ra được từ ba tập trong số đó.](figs/06-vi.svg)

Bờ giậu là tập đóng vì tích của hai dãy số hội tụ cũng hội tụ: nếu mọi tiếng chuông đều có $xy=100$ thì giới hạn của chúng cũng vậy. Giới hạn ấy vẫn có $x>0$: giới hạn của các số dương không thể nhỏ hơn $0$, còn $x=0$ thì cho $xy=0$.

Bảng này có quy luật, và giờ ta nói được lý do. Giả sử một tập hợp bị chặn và đóng. Mỗi dãy trong đó có một dãy con hội tụ, vì tập hợp bị chặn, và giới hạn thuộc tập hợp, vì tập đóng giữ lại các giới hạn. Vậy tập hợp ấy compact.

Nếu tập hợp không bị chặn, ai đó có thể rung chuông ở một chỗ cách cọc giữa hơn $1$ bước, rồi ở một chỗ cách hơn $2$ bước, rồi hơn $3$ bước. Dãy này không có dãy con nào có giới hạn, vì những tiếng về sau ra khỏi mọi vòng tròn. Còn nếu tập hợp không đóng thì theo truyện 2.2, có một dãy nằm trong tập hợp mà giới hạn ở ngoài. Mọi dãy con của dãy ấy đều có đúng giới hạn đó, nên không dãy con nào có giới hạn thuộc tập hợp. Vậy trong $\mathbb R^n$, một tập hợp là compact khi và chỉ khi nó đóng và bị chặn. Đó là định lý **Heine-Borel**. Cách nói thứ nhất nhắc đến những danh sách vô tận, chẳng ai thử hết được. Cách nói thứ hai chỉ có hai câu hỏi: tập hợp có giữ toàn bộ biên không, và có vòng tròn nào bao được cả tập hợp không?

## Hữu hạn vòng tròn là đủ

Nhiều cuốn sách giải thích từ này theo cách khác. Lấy những tập mở, chẳng hạn những hình tròn mở, rồi phủ kín tập hợp bằng chúng, dùng bao nhiêu tập cũng được, kể cả vô số. Đó là một **phủ mở**. Tập hợp là compact nếu từ phủ mở nào của nó ta cũng chọn ra được hữu hạn tập mà vẫn phủ kín.

Đồng cỏ không kể rào không qua được phép thử này. Hãy phủ nó bằng những hình tròn mở quanh cọc giữa, bán kính $50$, $66\frac23$, $75$, $80$, nói chung là $100\,(1-\frac1k)$. Con cừu nào cũng ở trong một hình nào đó. Nhưng nếu chỉ giữ hữu hạn hình thì hình lớn nhất vẫn dừng lại trước hàng rào, và còn một vành cỏ không được phủ.

![Hình 7. Những hình tròn lớn dần về phía hàng rào. Tất cả gộp lại thì phủ kín đồng cỏ không kể rào, nhưng hữu hạn hình thì bao giờ cũng bỏ sót một vành cỏ.](figs/07-vi.svg)

Trong $\mathbb R^n$, phép thử này cho đúng những tập compact như cách của ta. Ở đây ta tạm tin điều ấy. Lý do nằm ở Chương 5 của tập G1, và ta sẽ không dùng đến phép thử này.

## Con đường đã đi

![Hình 8. Từ giấc mơ đến tập compact.](figs/08-vi.svg)

Đêm ấy bác chăn cừu lại mơ thấy đàn cừu. Lần này bác đếm đủ mười bảy con qua cổng, đóng cổng lại, rồi ngủ một mạch đến sáng.

Sau nhà bác có một bờ đất cũ. Bờ đất mỏng dần, mỏng dần rồi hết hẳn bên một cây cọc. Oliver đã đi đến cây cọc này từ hai mươi phía, lần nào cũng đi thẳng, và lần nào độ cao của mặt đất cũng tiến đến $0$. Con dê cũng đã đi đến đó, nhưng nó chẳng nói gì. Nếu theo mọi lối thẳng độ cao đều tiến đến $0$, thì với ai đi tới đó cũng vậy chăng? Đó là chuyện của truyện sau.

## Bí mật toán học

> **Bị chặn:** $A$ bị chặn nếu có một số $R$ sao cho $\lVert x\rVert\le R$ với mọi $x\in A$.
>
> **Định lý Bolzano-Weierstrass:** mọi dãy bị chặn trong $\mathbb R^n$ đều có một dãy con hội tụ.
>
> **Compact:** $K$ là tập compact nếu mọi dãy trong $K$ đều có một dãy con hội tụ đến một điểm thuộc $K$.
>
> **Định lý Heine-Borel:** tập hợp $K\subseteq\mathbb R^n$ là compact khi và chỉ khi nó đóng và bị chặn.

Cách đọc các ký hiệu: $\mathbb R^n$ là tập hợp mọi điểm có $n$ tọa độ. Ký hiệu $\lVert x\rVert$ là khoảng cách từ $x$ đến cọc giữa, tức là điểm có mọi tọa độ bằng $0$. Dấu $\in$ đọc là "thuộc", dấu $\subseteq$ đọc là "nằm trọn trong".

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Bị chặn | Một vòng tròn lớn bao cả tập hợp | Không cho chuông chạy về nơi xa tít |
| Phần tư nhộn nhịp | Gấp bản đồ, giữ một phần tư có vô số tiếng chuông | Tìm ra chỗ dồn về mà không cần biết quy luật |
| Bolzano-Weierstrass | Các hình vuông lồng nhau, mỗi hình lấy một tiếng | Có được một giới hạn từ mọi danh sách bị chặn |
| Phía đông trước, phía bắc sau | Bó cỏ khô ở $(40;\ -30)$ | Nhớ rằng lần sau chỉ chọn trong phần còn lại |
| Compact | Không dãy tiếng chuông nào thoát được | Chắc rằng chỗ dồn về thuộc tập hợp |
| Heine-Borel | Hàng rào thuộc về đồng cỏ và vây kín đồng cỏ | Thử một tập hợp bằng hai câu hỏi |

## Thử nghĩ xem

1. Dải đất giữa hai bờ giậu gồm mọi điểm $(x;\ y)$ với $0\le x\le10$. Dải ấy có đóng không? Có compact không? Nếu không, hãy tìm một dãy tiếng chuông thoát được.
2. Tiếng chuông thứ $k$ vang lên ở $\bigl((-1)^k;\ \frac1k\bigr)$. Các tiếng chuông dồn về những chỗ nào?
3. Gộp hai tập compact lại thì có được một tập compact không? Còn gộp vô số tập compact thì sao?

::: {.answers}
**Lời giải.** 1. Dải ấy đóng vì có đủ cả hai bờ giậu, nhưng không bị chặn, nên không compact. Tiếng chuông thứ $k$ ở $(5;\ k)$ cho ta một dãy thoát được. 2. Về $(1;\ 0)$ với các tiếng số chẵn, và về $(-1;\ 0)$ với các tiếng số lẻ. 3. Hai tập thì được, vì gộp lại vẫn đóng và vẫn bị chặn. Vô số tập thì có khi không. Mỗi cây cọc ở $(1;\ 0)$, $(2;\ 0)$, $(3;\ 0)$, ... là một tập compact, nhưng gộp tất cả lại thì không bị chặn.
:::

## Ghi chú lịch sử

**Một cái tên không ai nhớ vì sao.** Maurice Fréchet đưa ra từ "compact" vào năm 1906, với nghĩa gần như nghĩa của ta. Không phải ai cũng thích. Schönflies đề nghị một cái tên như "lückenlos", nghĩa là không có kẽ hở, nhưng từ ngắn hơn vẫn ở lại. Cuối đời, khi có người hỏi vì sao chọn từ ấy, Fréchet chỉ đưa ra được một phỏng đoán, rồi nói thêm: đó chỉ là giả thuyết, vì ông đã quên hẳn lý do mình chọn.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics", mục "compact", MacTutor.*

**Những con cua cần đường đi.** Đảo Giáng Sinh ở Ấn Độ Dương là một nơi bị chặn, bốn bề là biển, và có rất nhiều cua đỏ. Khi cơn mưa đầu mùa đổ xuống, thường vào tháng Mười hoặc tháng Mười một, cua trên khắp đảo cùng lúc rời hang và kéo ra biển. Khi ấy một số đoạn đường phải cấm xe, và người ta còn bắc cả cầu cho cua đi qua đường.

*Nguồn: Parks Australia, "Red crab migration", Christmas Island National Park.*
