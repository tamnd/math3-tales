---
title: Chiếc tủ kính trống
form: 2
quote: "Thứ Bảy: đã phủi bụi. Không thấy chiếc rây đâu. Mọi thứ vẫn bình thường."
by: "Sổ vệ sinh của chiếc tủ kính"
---

Chiếc tủ kính ở sảnh hội quán có ba ổ khóa, và bên trong chẳng có gì. Tấm đệm đỏ không hằn một vết lõm nào. Bên dưới treo một tấm nhãn viền vàng: "Chiếc rây dứt khoát, không xây trên viên đá nào. Có tồn tại."

Oliver chạy đi báo bà thư ký là có trộm. Nhưng không mất thứ gì. Thứ bảy nào ông Cartan cũng tới. Ông là thợ làm rây, rây của hội quán đều mua của ông. Ông mở ba ổ khóa, phủi bụi tấm đệm, rồi khóa lại. Ông làm rất cẩn thận, và không hề cười.

Những chiếc rây dứt khoát khác, loại nhỏ, thì ông sẵn lòng cho xem. Ông có cả một vali. Còn chiếc này, ông bảo, ông biết chắc là có. Nhưng làm sao biết chắc về một chiếc rây mình chưa từng thấy, và ông cần đến nó làm gì mà tuần nào cũng phủi bụi chỗ của nó?

## Chiếc rây không bao giờ nhún vai

Ông Cartan lấy từ vali ra một chiếc rây nhỏ, và đặt lên bàn năm viên đá $a,b,c,d,e$. Cô bé Alice cứ việc chia chúng thành hai đống, thế nào cũng được. Chiếc rây sẽ giữ một trong hai đống, không bao giờ giữ cả hai, cũng không bao giờ bỏ cả hai.

| Một đống | Đống kia | Chiếc rây giữ |
|---|---|---|
| $\{a,b,c\}$ | $\{d,e\}$ | đống thứ nhất |
| $\{a,b\}$ | $\{c,d,e\}$ | đống thứ hai |
| $\{c\}$ | $\{a,b,d,e\}$ | đống thứ nhất |
| không có gì | $\{a,b,c,d,e\}$ | đống thứ hai |

Năm viên đá có $32$ tập hợp, tức là $16$ cách chia, và chiếc rây giữ $16$ tập. Một bộ lọc mà với mỗi tập $A$ đều giữ hoặc $A$, hoặc tất cả những gì ngoài $A$, gọi là một **siêu lọc**. Chiếc rây của họa sĩ Victor với con kiến thì không phải: hỏi đến "các chỗ ở giây chẵn", nó chỉ biết nhún vai.

Oliver tưởng mình đã nhìn ra mánh. Chiếc rây cho bỏ phiếu, đống nào đông hơn thì thắng! Năm viên đá thì không bao giờ hòa. Nhưng như vậy $\{a,b,c\}$ được giữ, $\{c,d,e\}$ cũng được giữ, và theo luật phần chung thì cả $\{c\}$ nữa. Một viên chọi bốn viên thì thắng phiếu làm sao được. Alice nhìn lại cái bảng. Trong đống nào được giữ cũng có viên $c$. Chiếc rây này **xây trên một viên đá**, và nó chỉ hỏi viên $c$ ở đâu.

![Hình 1. Ba cách chia năm viên đá. Đống được giữ tô lam, và viên c luôn ở trong đó. Bên dưới, nếu bỏ phiếu thì hai đống cùng được giữ, mà phần chung chỉ có một viên.](figs/01-vi.svg)

Câu hỏi trong thư viện cũng được trả lời ở đây. Với một chiếc rây dứt khoát thì không thêm vào được gì. Tập $A$ nào nó không giữ thì nằm hẳn ngoài một tập được giữ, nên thêm $A$ vào là tờ trống cũng vào theo. Còn nếu một bộ lọc *chưa* quyết định về $A$, nghĩa là không giữ $A$ mà cũng không giữ "phần ngoài $A$", thì vẫn còn chỗ. Khi ấy $A$ có điểm chung với mọi tập được giữ. Thật vậy, tập nào được giữ mà nằm hẳn ngoài $A$ thì đã kéo theo cả "phần ngoài $A$" vào rây rồi. Vậy có thể thêm $A$ cùng mọi phần chung. Những bộ lọc hết chỗ đúng là những bộ lọc dứt khoát.

Cũng có thể chia thành nhiều hơn hai phần. Sơn các viên đá thành đỏ, trắng, lam. Nếu đỏ không được giữ thì "trắng hoặc lam" được giữ. Nếu trắng cũng không được giữ thì "đỏ hoặc lam" được giữ, và phần chung là lam. Vậy trong hữu hạn phần, luôn có đúng một phần được giữ. Bây giờ chia năm viên đá thành năm đống, mỗi đống một viên. Đúng một đống được giữ, nên chiếc rây dứt khoát trên năm viên đá bao giờ cũng xây trên một viên. Có năm chiếc như vậy, và ông Cartan có đủ cả năm trong vali.

::: {.verse}
**Chiếc rây dứt khoát**

| Cứ chia hai đống mà coi,
| Rây tôi giữ một, chẳng đòi cả hai.
| Năm viên thì chẳng giấu ai,
| Viên c nằm đó, đống ngoài bỏ đi.
|
| Muôn ngàn con số kia thì
| Có rây thật đấy, lấy gì chỉ nhau?
| Chứng minh thì đủ trước sau,
| Mở tay ra chỉ thấy màu hư không.
:::

## Oliver làm cho hết danh sách

Giờ hãy lấy mọi số $1,2,3,\ldots$ và bộ lọc Fréchet, bộ lọc giữ một tập khi tập ấy chỉ thiếu hữu hạn số. Nó không xây trên số nào, vì số nào cũng có thể thiếu. Và nó để ngỏ rất nhiều. Chẵn hay lẻ? Nó nhún vai.

Oliver xin đứng ra quyết định những gì còn bỏ ngỏ, hết câu này đến câu khác. Cậu giữ các số chẵn. Làm thế được, vì chúng có số chung với mọi tập đang được giữ. Rồi cậu giữ các bội của $4$, rồi các bội của $8$, rồi các bội của $16$.

| Sau quyết định | Số nhỏ nhất còn lại | Đã rơi ra |
|---:|---:|---|
| $1$ | $2$ | mọi số lẻ |
| $2$ | $4$ | thêm $2,6,10,\ldots$ |
| $3$ | $8$ | thêm $4,12,20,\ldots$ |
| $10$ | $1024$ | mọi số nhỏ hơn $1024$ |

Sau vô hạn quyết định thì số nào cũng đã rơi ra, đúng như mong muốn, vì rây không được xây trên số nào. Vậy cậu đã xong chưa? Alice hỏi về đống $2,8,32,128,\ldots$, cứ nhân $4$ mãi. Trong đống ấy có vô số bội của $8$, mà ngoài đống cũng còn vô số bội của $8$, chẳng hạn $16,64,256,\ldots$ Với $16$, với $32$ và với mọi quyết định về sau cũng vậy. Thế là câu hỏi này vẫn còn bỏ ngỏ.

![Hình 2. Năm quyết định đầu tiên của Oliver. Hàng sau giữ ít số hơn hàng trước. Chỗ có hai dấu chấm là chỗ bỏ bớt số không vẽ. Hàng nào cũng có số thuộc đống màu cam 2, 8, 32, 128, và cũng có số nằm ngoài đống ấy, chẳng hạn 16 và 64 ở hàng bội của 8.](figs/02-vi.svg)

Không phải tại cậu xui. Ai đưa ra danh sách quyết định nào thì cũng tìm được một câu hỏi như thế. Ta lấy một số trong tập được giữ thứ nhất, một số lớn hơn trong phần chung của hai tập đầu, một số lớn hơn nữa trong phần chung của ba tập đầu, cứ thế tiếp. Số thứ nhất, thứ ba, thứ năm thì cho vào đống, số thứ hai, thứ tư, thứ sáu thì để ngoài. Danh sách kia chưa hề nói gì về cái đống này. Gộp hết các câu hỏi về các tập hợp số lại thì không danh sách 1, 2, 3 nào chứa nổi.

## Tấm nhãn nói gì

Vậy là sẽ không ai làm xong chiếc rây như thế theo từng bước. Thế mà tấm nhãn vẫn ghi "có tồn tại". Mấy chữ này rất dễ bị hiểu lầm. Chúng không nói rằng đã có người thấy vật ấy, hay làm ra được nó. Chúng nói rằng có thể chứng minh là có, từ những nguyên lý mà toán học đã thống nhất với nhau.

Nguyên lý cần dùng ở đây là **tiên đề chọn**, đã từng giúp ta viết kín các trang nhật ký cho tấm thẻ đỏ. Ở một dạng hợp với việc này, gọi là bổ đề Zorn, nó nói như sau: lấy một họ bộ lọc, và trong họ ấy một xích, tức là những bộ lọc mà cứ hai cái thì cái này nằm trong cái kia. Nếu với mỗi xích, trong họ đều có một bộ lọc chứa cả xích, thì trong họ có một bộ lọc không thể thêm vào được gì. Ta lấy họ gồm mọi bộ lọc chứa một bộ lọc cho trước. Gặp một xích thì gộp tất cả các bộ lọc trong xích lại. Ba luật vẫn đúng, và kết quả vẫn chứa bộ lọc cho trước, nên cũng thuộc họ ấy. Vậy bộ lọc nào cũng nằm trong một siêu lọc. Bộ lọc Fréchet cũng thế, và siêu lọc ấy không xây trên số nào, vì bộ lọc Fréchet đã bỏ được từng số. Chiếc rây như vậy gọi là siêu lọc **tự do**.

Đó là chiếc nào? Chứng minh không nói. Nếu bạn muốn giữ các số chẵn thì cứ quyết định trước như Oliver, rồi để bổ đề làm tiếp từ đó. Nhưng đấy mới là một câu hỏi, còn quy tắc trả lời hết mọi câu thì chứng minh không cho. Mà bỏ hẳn mọi dạng chọn thì không chứng minh nổi: những tiên đề thông thường còn lại không đủ sức. Vậy chiếc tủ vẫn để trống. Ông Cartan không lấy thế làm phiền. Tấm nhãn nói sao thì ông tin vậy, và ông phủi bụi tấm đệm.

![Hình 3. Bên trái là chiếc rây nhỏ xây trên viên c. Bên phải là chiếc tủ kính. Vật trong tủ thì chứng minh được là có, nhưng không đưa ra xem được.](figs/03-vi.svg)

::: {.verse}
**Ở sảnh hội quán**

| Tấm đệm nhung màu đỏ,
| Không một vết lõm nào.
| Tấm nhãn viền vàng chóe,
| Cậu bé cúi nhìn vào.
|
| Người phủi tủ lắc đầu:
| "Tôi chỉ nói là có.
| Chứng minh thì đây này,
| Đòi xem thì chịu đó."
:::

## Tới được đâu là tới hẳn

Một chiếc rây như thế dùng để làm gì? Đặt nó lên một không gian, và giả sử $p$ là một điểm tụ của nó. Bộ lọc thường thì chưa chắc đã đi tới đó. Chiếc rây dứt khoát thì phải tới. Lấy một lân cận $N$ của $p$. Nếu $N$ không được giữ thì mọi thứ ngoài $N$ được giữ, mà tập này không có điểm chung với $N$. Nhưng $N$ có điểm chung với mọi tập được giữ. Vậy $N$ được giữ, và chiếc rây đi tới $p$. Siêu lọc hội tụ đến mọi điểm tụ của mình.

Cho qua máy, nó vẫn dứt khoát: ảnh của siêu lọc là siêu lọc, vì với mỗi tập $B$ các kết quả, hoặc những đầu vào dẫn tới $B$ được giữ, hoặc những đầu vào còn lại được giữ. Lấy một chiếc rây tự do trên các buổi tối $1,2,3,\ldots$ của ông Moore, người vẫn đi đi về về giữa hai căn lều. Ảnh của nó trên hai căn lều cũng dứt khoát, mà trên hai điểm thì thế nghĩa là nó xây trên một trong hai căn. Đó là lều $0$ nếu các tối lẻ được giữ, là lều $1$ nếu các tối chẵn được giữ. Vậy là chiếc rây đã tới nơi, có điều tấm nhãn không ghi là nơi nào. Còn ông Moore thì chưa. Ông giữ chìa khóa, đi tiếp sang lều bên kia, và chỉ hỏi nên để đôi dép ở lều nào cho chiếc rây dễ thấy.

## Chiếc vali và những tấm thảm

Chiếc vali của ông Bernard, hồi Chương 5, cũng để ở sảnh. Một không gian là compact nếu lấy những tấm thảm (tập mở) nào phủ kín sàn thì cũng chọn ra được hữu hạn tấm mà sàn vẫn kín. Các số từ $0$ đến $1$, kể cả hai đầu, là một sàn như thế. Bỏ đầu $1$ đi thì không: các tấm thảm từ $0$ tới $\frac12$, tới $\frac34$, tới $\frac78$, cứ thế mãi, phủ kín tất cả, nhưng hữu hạn tấm bao giờ cũng để trơ một mảng. Ông Cartan quả quyết rằng nói bằng rây của ông cũng được, không cần tấm thảm nào: **một không gian là compact khi và chỉ khi mọi siêu lọc trên đó đều hội tụ.**

Nói bằng lời thường: chiếc rây nào không đi tới đâu là đã lọt mất qua một lỗ hổng, mà sàn compact thì không có lỗ hổng. Trước hết, cho sàn nhà là compact. Giả sử có một chiếc rây dứt khoát không đi tới điểm nào. Khi ấy điểm $p$ nào cũng có một lân cận không được giữ, trong đó có một tấm thảm mở nằm dưới $p$, và tấm này cũng không được giữ. Tất cả các tấm ấy phủ kín sàn, vậy hữu hạn tấm đã đủ phủ kín. Không tấm nào được giữ, nên với mỗi tấm, phần sàn bên ngoài được giữ. Vậy phần chung của hữu hạn tập ấy cũng được giữ. Nhưng không có điểm nào nằm ngoài tất cả các tấm. Thế là tờ trống ở trong rây, mà điều ấy bị cấm.

Bây giờ đến chiều ngược lại. Giả sử có những tấm thảm phủ kín sàn, nhưng hữu hạn tấm thì không bao giờ đủ. Mỗi lần chọn hữu hạn tấm lại có một mảng sàn còn trơ. Gộp hai lần chọn lại, mảng còn trơ nằm trong cả hai mảng trơ kia. Vậy các mảng trơ làm thành một cơ sở bộ lọc, và không mảng nào trống. Đến đây ông Cartan bước lại chỗ chiếc tủ kính. Ông cần một chiếc rây dứt khoát giữ mọi mảng ấy, và chỉ có tấm nhãn hứa với ông là có. Nếu nó đi tới một điểm $p$ thì phải có một tấm thảm nằm dưới $p$. Tấm thảm là tập mở, nên được giữ. Nhưng phần sàn ngoài tấm thảm ấy là một trong các mảng trơ, nên cũng được giữ. Không thể như thế. Vậy chiếc rây này không đi tới đâu cả.

![Hình 4. Hàng trên, hữu hạn tấm thảm phủ kín sàn. Nếu mọi phần bên ngoài chúng đều được giữ thì phần chung chẳng còn gì. Hàng dưới, hữu hạn tấm luôn để lại một mảng trơ, và các mảng trơ làm thành một cơ sở bộ lọc. Đầu bên phải nét đứt là đầu không thuộc sàn.](figs/04-vi.svg)

## Cắt hình vuông làm bốn

Hãy thử trên một hình vuông cạnh $1$. Cắt nó thành bốn hình vuông cạnh $\frac12$, và mỗi điểm nằm trên vết cắt chỉ giao cho một hình. Có đúng một phần tư được giữ. Ta lại cắt phần ấy làm bốn, cứ thế tiếp. Sau $k$ lần cắt, cạnh là $\frac1{2^k}$ và đường chéo là $\frac{\sqrt2}{2^k}$. Các hình vuông được giữ lồng vào nhau, và nếu kể cả cạnh thì chúng có một điểm chung $p$. Bây giờ vẽ quanh $p$ một vòng bán kính $\frac1{10}$.

| Sau lần cắt | Cạnh | Đường chéo | Chắc chắn nằm trong vòng? |
|---:|---:|---:|---|
| $1$ | $0{,}5$ | $0{,}707$ | chưa |
| $2$ | $0{,}25$ | $0{,}354$ | chưa |
| $3$ | $0{,}125$ | $0{,}177$ | chưa |
| $4$ | $0{,}0625$ | $0{,}088$ | rồi |

Hình vuông thứ tư được giữ và nằm trong vòng, nên cái vòng được giữ. Vòng nhỏ hơn thì chỉ cần cắt thêm vài lần. Vậy mọi chiếc rây dứt khoát trên hình vuông đều đi tới một điểm, và hình vuông là compact.

![Hình 5. Phần tư được giữ sau một, hai, ba và bốn lần cắt. Sau lần cắt thứ tư, nó nằm trong vòng nét đứt quanh p.](figs/05-vi.svg)

Nơi nào có lỗ để lọt ra thì không được như vậy. Trên cả đường thẳng, các tia $(r,\infty)$ làm thành một cơ sở bộ lọc, nên theo tấm nhãn, có một chiếc rây dứt khoát giữ hết các tia. Nó không đi tới số nào, và đường thẳng không compact. Trên con đường dài đã bỏ mất cánh cổng thì các dãy chẳng nhận ra điều gì. Không danh sách nào đi hết được con đường ấy, nên dãy nào cũng nằm gọn trong một đoạn có hai đầu, và ở đó nó có một dãy con có giới hạn. Nhưng cuốn nhật ký ghi mọi cột mốc thì không có điểm tụ nào, và con đường không compact. Dùng nhật ký thì lại đúng, vì chiếc rây của một lưới nằm trong một chiếc rây dứt khoát, chiếc này đi tới đâu thì có một lưới con đi tới đó: **một không gian là compact khi và chỉ khi mọi lưới trong đó đều có một lưới con có giới hạn.**

## Con đường đã đi

![Hình 6. Từ năm viên đá đến hình vuông, đi ngang qua một chiếc tủ kính trống.](figs/06-vi.svg)

Đó là buổi tối cuối cùng của mùa đông. Các nhà thám hiểm đang thu xếp hành lý. Oliver đã thấy những danh sách quá ngắn, một cuốn sách có hai chiếc đồng hồ, một chiếc rây giữ những điều chắc chắn, và một chiếc rây không được xem. Cậu bảo cậu nhìn mãi mỏi mắt rồi, giờ cậu muốn tự tay làm. Trên bàn bếp vẫn còn ba viên đá, một tờ giấy và những số trang của hai chiếc đồng hồ. Với chừng ấy thứ thì thử được trò gì?

## Bí mật toán học

> **Siêu lọc.** Một bộ lọc $\mathcal U$ trên $X$ là siêu lọc nếu với mỗi $A\subseteq X$ có $A\in\mathcal U$ hoặc $X\setminus A\in\mathcal U$. Đó đúng là những bộ lọc không nằm trong bộ lọc nào lớn hơn. Nếu $X=A_1\cup\cdots\cup A_k$ được chia thành $k$ phần không có điểm chung thì có đúng một phần thuộc $\mathcal U$.
>
> **Sự tồn tại.** Với một điểm $c$, các tập chứa $c$ làm thành một siêu lọc. Trên tập hữu hạn thì không có siêu lọc nào khác. Với tiên đề chọn, bộ lọc nào cũng nằm trong một siêu lọc, nên trên mọi tập vô hạn đều có siêu lọc không xây trên điểm nào.
>
> **Giới hạn.** Siêu lọc hội tụ đến mọi điểm tụ của mình. Ảnh của siêu lọc là siêu lọc.
>
> **Compact.** Với một không gian $X$, những câu sau nói cùng một điều: $X$ là compact, mọi bộ lọc trên $X$ có điểm tụ, mọi siêu lọc trên $X$ hội tụ, mọi lưới trong $X$ có một lưới con hội tụ.

Ký hiệu $X\setminus A$ chỉ mọi điểm của $X$ không nằm trong $A$, còn $A\cup B$ chỉ những điểm nằm trong $A$ hoặc trong $B$. Để có "bộ lọc nào cũng nằm trong một siêu lọc", người ta không cần đến trọn tiên đề chọn, nhưng vẫn cần một điều gì đó thuộc loại ấy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Siêu lọc | Chiếc rây giữ một đống trong mỗi cách chia | Không bao giờ còn lưỡng lự |
| Xây trên một viên đá | Viên $c$ trong mọi đống được giữ | Biết hết các chiếc rây dứt khoát trên một tập hữu hạn |
| Siêu lọc tự do | Chiếc tủ kính trống và tấm nhãn | Dùng điều đã chứng minh, và không nhận là đưa ra xem được |
| Điểm tụ | Tới được đâu là tới hẳn | Từ một điểm tụ có ngay giới hạn |
| Compact | Sàn còn trơ, và chiếc rây giữ các mảng trơ | Nói chuyện thảm bằng giới hạn, nói chuyện giới hạn bằng thảm |

## Thử nghĩ xem

1. Sáu viên đá có bao nhiêu tập hợp, và một chiếc rây dứt khoát giữ bao nhiêu tập? Có bao nhiêu chiếc rây dứt khoát?
2. Một chiếc rây tự do trên $1,2,3,\ldots$ gặp cách chia các số thành những phần $\{1\},\{2\},\{3\},\ldots$ Nó giữ phần nào? Vì sao điều này không trái với luật về các phần?
3. Phải cắt hình vuông mấy lần nếu vòng có bán kính $\frac1{100}$?

::: {.answers}
**Lời giải.** 1. Có $64$ tập, tức là $32$ cách chia, nên nó giữ $32$ tập. Có sáu chiếc rây dứt khoát, mỗi viên đá một chiếc. 2. Không giữ phần nào, vì nó không xây trên số nào. Luật kia nói về hữu hạn phần, còn ở đây có vô hạn phần. 3. Cần $\frac{\sqrt2}{2^k}<\frac1{100}$, tức là $2^k>141{,}4\ldots$ Vì $2^7=128$ còn thiếu và $2^8=256$ thì đủ, nên cắt tám lần là được.
:::

## Ghi chú lịch sử

**Người đứng sau chiếc rây.** Ông Henri Cartan ngoài đời không làm đồ bếp. Năm 1935 ông là một trong những người lập ra nhóm viết sách dưới cái tên bịa Bourbaki. Năm 1937 ông công bố ở Paris hai bài ngắn, "Théorie des filtres" và "Filtres et ultrafiltres", bài thứ nhất chỉ có bốn trang. Năm 1940 ra tập sách của Bourbaki về tô pô, trong đó giới hạn được trình bày bằng bộ lọc. Về sau ông kể những cuốn sách ấy ra đời thế nào: bản thảo được đọc to lên rồi bị mổ xẻ, có chương phải viết đến chín bản, "nhưng chúng tôi vẫn là bạn tốt của nhau". Cuối cùng thì ai cũng mệt. Ở đó mà có một chiếc rây quyết định ngay được mọi câu hỏi thì hẳn được chào đón lắm.

**Cần chọn đến mức nào?** Nếu ta chỉ tin rằng bộ lọc nào cũng nằm trong một siêu lọc, thì có lấy lại được trọn tiên đề chọn không? J. D. Halpern và A. Levy đã chứng minh là không. Bài báo năm 1971 của họ nói nguyên lý ấy bằng lời khác, lời của đại số. Vậy tấm nhãn trên tủ kính chỉ đòi ta tin một điều yếu hơn tiên đề chọn, nhưng không phải tự dưng mà có.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Henri Paul Cartan" và "Bourbaki: the pre-war years", MacTutor History of Mathematics Archive; H. Cartan, Comptes Rendus de l'Académie des Sciences 205 (1937), tr. 595 đến 598 và 777 đến 779; J. L. Bell, "The Axiom of Choice", Stanford Encyclopedia of Philosophy.*
